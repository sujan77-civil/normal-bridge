# OpenSeesPy core
import openseespy.opensees as ops
import opsvis as opsv
import numpy as np
import matplotlib.pyplot as plt
import math
import build_model as bm
import gravity_analysis as ga
import model_analysis as ma
import pushover_function as pf


pushoverLcForceName = 'Pushover_Lc_Force'
pushoverLcDispName = 'Pushover_Lc_Disp'
pushoverDcForceName = 'Pushover_Dc_Force'

runAnalysisLcF = False
runAnalysisLcD = True
runAnalysisDcF = False

NAnalysisSteps = np.array([208, 500, 5000])

# =============================================================================
# Load control with force
# =============================================================================

ops.wipe()
if runAnalysisLcF == True:

    # Build Model
    bm.build_model()

    # opp.plot_model()

    # Run Analysis
    pf.getPushoverRecorders(pushoverLcForceName, pushoverLcForceName)
    pf.PushoverLcF(int(NAnalysisSteps[0]))
    ops.wipe()

    # Plot Analysis
    pf.plotPushover(pushoverLcForceName, pushoverLcForceName)


# =============================================================================
# Load control with Disp
# =============================================================================
ops.wipe()

if runAnalysisLcD == True:

    # Build Model
    bm.build_model()

    # opp.plot_model()

    # Run Analysis
    pf.getPushoverRecorders(pushoverLcDispName, pushoverLcDispName)
    pf.PushoverLcD(int(NAnalysisSteps[1]))
    pf.ops.wipe()

    # Plot Analysis
    pf.plotPushover(pushoverLcDispName, pushoverLcDispName)
    plt.show()


# =============================================================================
# Disp control with force
# =============================================================================
ops.wipe()

if runAnalysisDcF == True:

    # Build Model
    bm.build_model()

    # opp.plot_model()

    # Run Analysis
    pf.getPushoverRecorders(pushoverDcForceName, pushoverDcForceName)
    pf.PushoverDcF(int(NAnalysisSteps[2]))
    pf.ops.wipe()

    # Plot Analysis
    pf.plotPushover(pushoverDcForceName, pushoverDcForceName)
