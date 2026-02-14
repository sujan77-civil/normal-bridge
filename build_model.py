# OpenSeesPy core
import openseespy.opensees as ops

# Visualization
import opsvis as opsv

# Numerical utilities
import numpy as np

import matplotlib.pyplot as plt

import math

import element_and_load as el
# define the the section and build the model


def build_model():
    ops.wipe()
    ops.model('basic', '-ndm', 3, '-ndf', 6)
    # #define the nodes of the streucturtes
    ops.node(99, 0.0, 7.0, 0.0)
    ops.node(150, 40, 7.0, 0.0)
    ops.node(299, 20.0, 0.0, -7.09)
    ops.node(399, 20.0, 0.0, 7.09)

    # define all the node for the struucture

    # for in x direction
    el.pointx_plot(40, 100)

    # for in z direction
    ops.node(200, 20.0, 7, -7.09)
    ops.node(214, 20.0, 7, 7.09)
    el.pointz_plot(12, 201)

    # function for to plot the point in y direction for the pier
    el.point_y1_plot(7, 300)

    # function for to plot the point in y direction for the pier
    el.point_y2_plot(7, 400)

    # geometric transformation of the beam and column
    column_IDTransf = 1
    beamX_IDTransf = 2
    beamZ_IDTransf = 3
    column_IDTransf_R = 4
    beamZ_IDTransf_S = 5
    beamZ_IDTransf_E = 6
    ops.geomTransf('PDelta', column_IDTransf, 1, 0, 0)
    ops.geomTransf('Linear', beamX_IDTransf, 0, 1, 0)
    ops.geomTransf('Linear', beamZ_IDTransf, 0, 1, 0)
    ops.geomTransf('Linear', column_IDTransf_R, 1, 0,
                   0, '-jntOffset', 0, 0, 0, 0, -0.5, 0)
    ops.geomTransf('Linear', beamZ_IDTransf_S, 1, 0,
                   0, '-jntOffset', 0, 0, 0.4, 0, 0, 0)
    ops.geomTransf('Linear', beamZ_IDTransf_E, 1, 0, 0,
                   '-jntOffset', 0, 0, 0, 0, 0, -0.4)

    # define the section of the bridge deck element
    # ele_elastic(start ,end ,Area, E_mod, G_mod, Jxx, Iy, Iz, transfTag)
    el.elex_elastic(100, 140, 6.9353, 3e10, 1.25e10, 0.3237,
                    118.7519, 1.4313, beamX_IDTransf)

    # define the section of the bridge pier cap element
    el.elez_elastic(200, 214, 2, 3e10, 1.25e10, 0.458, 0.6667, 0.1667,
                    beamZ_IDTransf, beamZ_IDTransf_S, beamZ_IDTransf_E)

    # define the section and material properties for the pier
    mm = 1e-3
    # number of bars use in the section across the pier
    numBarsSec = 30
    # concrete cover of the pier
    coverSec = 50*mm
    # compressive strength of the concrete
    fc = -40e6
    # diameter of the bar element
    bar_dia = 57.33*mm
    # overall outer diameter of the pier
    DSec = 1.7
    # area of the reinforcement
    barAreaSec = (3.1415 * bar_dia**2) / 4
    # radius of section
    ro = DSec / 2
    # ------------------
    ColSecTag = 1
    # MATERIAL parameters -------------------------------------------------------------------
    IDconcCore = 1 				# material ID tag -- confined core concrete  - COLUMN
    IDconcCover = 2 				# material ID tag -- unconfined cover concrete  - COLUMN
    IDreinf = 3 				# material ID tag -- reinforcement  - COLUMN & BEAM

    # nominal concrete compressive strength
    # Concrete Elastic Modulus (the term in sqr root needs to be in psi
    Ec = 4700 * math.sqrt(40) * 1e6

    # confined concrete
    Kfc = 1.3			# ratio of confined to unconfined concrete strength
    fc1C = Kfc*fc		# CONFINED concrete (mander model), maximum stress
    eps1C = 2*fc1C/Ec  # strain at maximum stress
    fc2C = 0.2*fc1C		# ultimate stress
    eps2C = 5*eps1C		# strain at ultimate stress

    # unconfined concrete
    # UNCONFINED concrete (todeschini parabolic model), maximum stress
    fc1U = fc
    eps1U = -0.0025			# strain at maximum strength of unconfined concrete
    fc2U = 0.2*fc1U		# ultimate stress
    eps2U = -0.012			# strain at ultimate stress
    Lambda = 0.1				# ratio between unloading slope at $eps2 and initial slope $Ec

    # tensile-strength properties
    ftC = -0.55*fc1C		# tensile strength +tension
    ftU = -0.55*fc1U		# tensile strength +tension
    Ets = ftU/0.002		# tension softening stiffness

    # REBAR MATERIAL PROPERTIES:
    Fy = 4.6e8			# Steel rebar yield stress
    Cy = 0.02			# Steel rebar yield strain
    Es = 2e11				# modulus of steel
    Bs = 0.01				# strain-hardening ratio
    R0 = 18.0				# control the transition from elastic to plastic branches
    cR1 = 0.925				# control the transition from elastic to plastic branches
    cR2 = 0.15				# control the transition from elastic to plastic branches

    nu = 0.2
    G = Ec / (2*(1+nu))
    J = math.pi * ro**4 / 2
    GJ = G * J

    ops.uniaxialMaterial('Concrete02', IDconcCore, fc1C, eps1C, fc2C,
                         # build cover concrete (confined)
                         eps2C, Lambda, ftC, Ets)
    ops.uniaxialMaterial('Concrete02', IDconcCover, fc1U, eps1U, fc2U,
                         # build cover concrete (unconfined)
                         eps2U, Lambda, ftU, Ets)
    ops.uniaxialMaterial('Steel02', IDreinf, Fy, Es, Bs,
                         R0, cR1, cR2)  # build reinforcement material

    # FIBER SECTION properties -------------------------------------------------------------
    ri = 0.0			# inner radius of the section, only for hollow sections
    ro = DSec/2  # overall (outer) radius of the section
    rc = ro - coverSec					# Core radius
    nfCoreR = 80		# number of radial divisions in the core (number of "rings")
    nfCoreT = 80		# number of theta divisions in the core (number of "wedges")
    nfCoverR = 40		# number of radial divisions in the cover
    nfCoverT = 80		# number of theta divisions in the cover

    # RETROFITTED SECTION:
    # section('Fiber', secTag, '-GJ', GJ)
    ops.section('Fiber', ColSecTag, '-GJ', GJ)
    # Define the core patch
    ops.patch('circ', IDconcCore, nfCoreT, nfCoreR, 0, 0, ri, rc, 0, 360)
    # Define the four cover patches
    ops.patch('circ', IDconcCover, nfCoverT, nfCoverR, 0, 0, rc, ro, 0, 360)
    # Define reinfocement layers
    theta = 360.0/numBarsSec  # Determine angle increment between bars
    # Define the reinforcing layer
    ops.layer('circ', IDreinf, numBarsSec, barAreaSec, 0, 0, rc, theta, 360)

    # beamIntegration('Lobatto', tag, secTag, N)
    integrationTag = 1
    ops.beamIntegration('Lobatto', integrationTag, ColSecTag, 10)

    # plot for the first pier
    el.eley_elastic(300, 7, column_IDTransf, column_IDTransf_R, integrationTag)

    # plot for the second pier
    el.eley_elastic(400, 7, column_IDTransf, column_IDTransf_R, integrationTag)

    # define the constrain in structure
    ops.fix(99, 1, 1, 1, 1, 1, 1)
    ops.fix(100, 0, 1, 0, 0, 0, 0)
    ops.fix(150, 1, 1, 1, 1, 1, 1)
    ops.fix(140, 0, 1, 0, 0, 0, 0)
    ops.fix(299, 1, 1, 1, 1, 1, 1)
    ops.fix(399, 1, 1, 1, 1, 1, 1)
    ops.fix(300, 1, 1, 1, 0, 0, 0)
    ops.fix(400, 1, 1, 1, 0, 0, 0)

    # define zero length element
    # element('zeroLength', eleTag, *eleNodes, '-mat', *matTags, '-dir', *dirs, <'-doRayleigh', rFlag=0>, <'-orient', *vecx, *vecyp>)
    ops.uniaxialMaterial('Elastic', 8, Ec)
    ops.element('zeroLength', 10, 99, 100, '-mat', 8, 8, '-dir', 3, 6)
    ops.element('zeroLength', 11, 150, 140, '-mat', 8, 8, '-dir', 3, 6)

    # define zero length section
    # element('zeroLengthSection', eleTag, *eleNodes, secTag, <'-orient', *vecx, *vecyp>, <'-doRayleigh', rFlag>)
    ops.element('zeroLengthSection', 12, 299, 300, ColSecTag)
    ops.element('zeroLengthSection', 13, 399, 400, ColSecTag)

    # define the rigid link elements
    # rigidLink(type, rNodeTag, cNodeTag)
    ops.rigidLink('beam', 120, 207)
    ops.rigidLink('beam', 200, 307)
    ops.rigidLink('beam', 214, 407)

    # Assign the nodel mass of the structure
    density = 2400  # kg/m3

    # Assign the nodel mass of the structure for x beam
    el.mass_node(density, 40, 100, 6.9353)

    ops.timeSeries('Constant', 100)
    ops.pattern('Plain', 100, 100)
    # Assign actual mass to the load for the gravity analysis in x
    el.mass_node_G(density, 40, 100, 6.9353)

    # Assign the nodel mass of the structure for z beam
    el.mass_node(density, 14, 200, 2)

    # Assign actual mass to the load for the gravity analysis in x
    el.mass_node_G(density, 14, 200, 2)

    # Assign the nodel mass of the structure for y first pier
    diameter = 1.7
    el.mass_node(density, 7, 300, (3.14*diameter**2)/4)

    # Assign the nodel mass of the structure for y second pier
    diameter = 1.7
    el.mass_node(density, 7, 400, (3.14*diameter**2)/4)

    # Assign the nodel mass of the structure for y first pier
    diameter = 1.7
    el.mass_node_G(density, 7, 300, (3.14*diameter**2)/4)
    el.mass_node_G(density, 7, 400, (3.14*diameter**2)/4)


build_model()
