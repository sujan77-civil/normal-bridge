# define the pushover analysis for load control force conversion criteria
import openseespy.opensees as ops
import opsvis as opsv
import matplotlib.pyplot as plt
import numpy as np
N = 1
kN = 1000*N
m = 1


def PushoverLcF(Nsteps):

    ControlNode = 4
    ControlNodeDof = 1
    dForce = 1.*kN

    # Define time series
    #  timeSeries('Constant', tag, '-factor', factor=1.0)
    ops.timeSeries('Constant', 1)
    ops.timeSeries('Linear', 2)

    # define loads
    ops.pattern('Plain', 1, 2)
    ops.load(ControlNode, dForce, 0., 0.)

    # Define Analysis Options
    # create SOE
    ops.system("BandGeneral")
    # create DOF number
    ops.numberer("Plain")
    # create constraint handler
    ops.constraints("Transformation")
    # create integrator
    ops.integrator("LoadControl", 1.0)
    # create algorithm
    ops.algorithm("Newton")
    # create analysis object
    ops.analysis("Static")

    # Create Test
    ops.test('NormDispIncr', 1.*10**-11, 50)

    # Run Analysis

    ops.record()
    ok = ops.analyze(Nsteps)


# define the pushover analysis for load control displacement conversion criteria
def PushoverLcD(Nsteps):
    ControlNode = 120
    ControlNodeDof = 2
    du = 0.00001*m

    # Define time series
    #  timeSeries('Constant', tag, '-factor', factor=1.0)
    ops.timeSeries('Constant', 1)
    ops.timeSeries('Linear', 2)

    # define loads
    ops.pattern('Plain', 1, 2)
    ops.sp(ControlNode, ControlNodeDof, du)

    # Define Analysis Options
    # create SOE
    ops.system("BandGeneral")
    # create DOF number
    ops.numberer("Plain")
    # create constraint handler
    ops.constraints("Transformation")
    # create integrator
    ops.integrator("LoadControl", .1)
    # create algorithm
    ops.algorithm("Newton")
    # create analysis object
    ops.analysis("Static")

    # Create Test
    ops.test('NormDispIncr', 1.*10**-6, 100)

    # Run Analysis

    ops.record()
    for step in range(Nsteps):
        ok = ops.analyze(1)

        if ok != 0:
            print(f"⚠️ Convergence failed at step {step}")

            # Try alternative algorithms
            print("  Trying ModifiedNewton...")
            ops.algorithm("ModifiedNewton")
            ok = ops.analyze(1)

            if ok != 0:
                print("  Trying NewtonLineSearch...")
                ops.algorithm("NewtonLineSearch")
                ok = ops.analyze(1)

            if ok != 0:
                print(f"❌ Analysis FAILED at step {step}")
                return False

            # Reset to Newton if successful
            ops.algorithm("Newton")

        # Progress update every 10 steps
        if step % 10 == 0:
            disp = ops.nodeDisp(ControlNode, ControlNodeDof)
            print(f"Step {step}/{Nsteps}: Displacement = {disp*1000:.4f} mm")

    print("✅ Pushover analysis completed successfully!")
    return True
    nn = 0


# define the pushover analysis for displacement control force conversion criteria
def PushoverDcF(Nsteps):

    ControlNode = 4
    ControlNodeDof = 1
    dForce = 1.*kN
    du = 0.00001*m

    # Define time series
    #  timeSeries('Constant', tag, '-factor', factor=1.0)
    ops.timeSeries('Constant', 1)
    ops.timeSeries('Linear', 2)

    # define loads
    ops.pattern('Plain', 1, 2)
    ops.load(ControlNode, dForce, 0., 0.)

    # Define Analysis Options
    # create SOE
    ops.system("BandGeneral")
    # create DOF number
    ops.numberer("Plain")
    # create constraint handler
    ops.constraints("Transformation")
    # create integrator
    ops.integrator("DisplacementControl", ControlNode, ControlNodeDof, du)
    # create algorithm
    ops.algorithm("Newton")
    # create analysis object
    ops.analysis("Static")

    # Create Test
    ops.test('NormDispIncr', 1.*10**-11, 50)

    # Run Analysis

    ops.record()

    ok = ops.analyze(Nsteps)


# define the recorder funtion to plot the pushover curve
def getPushoverRecorders(OuputDirName, AnalysisName):

    baseName = OuputDirName + '\\' + AnalysisName

    ops.recorder('Node', '-file', baseName + '_Top_Dsp.out',
                 '-time', '-nodeRange', 120, 120, '-dof', 1, 2, 3, 'disp')
    ops.recorder('Node', '-file', baseName + '_Reactions_1.out',
                 '-time', '-nodeRange', 400, 400, '-dof', 1, 2, 3, 'reaction')
    ops.recorder('Node', '-file', baseName + '_Reactions_2.out',
                 '-time', '-nodeRange', 300, 300, '-dof', 1, 2, 3, 'reaction')


# define theh function to plot the displacement vs base-shear curve
def plotPushover(OuputDirName, AnalysisName):

    baseName = OuputDirName + '\\' + AnalysisName
    dispFileName = baseName + '_Top_Dsp.out'
    reaction_1FileName = baseName + '_Reactions_1.out'
    reaction_2FileName = baseName + '_Reactions_2.out'

    Disp = np.loadtxt(dispFileName, delimiter=' ')
    Reactions_1 = np.loadtxt(reaction_1FileName, delimiter=' ')
    Reactions_2 = np.loadtxt(reaction_2FileName, delimiter=' ')

    x = Disp[:, 2]
    shear = Reactions_1[:, 2]+Reactions_2[:, 2]

    fig, ax = plt.subplots()
    ax.plot(x, shear)

    print('recorder has been created')

    # return Disp, Reactions_1
