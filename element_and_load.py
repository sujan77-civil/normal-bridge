# OpenSeesPy core
import openseespy.opensees as ops

# Visualization
import opsvis as opsv

# Numerical utilities
import numpy as np

import matplotlib.pyplot as plt

import math


# function for to plot the point in x direction discrite way


def pointx_plot(dis, last_point):
    for i in range(dis+1):
        ops.node(last_point+i, i, 7, 0)
        # print (f'the point is defined for the {last_point+i} tag as {ops.nodeCoord(last_point+i)}')

# function for to plot the point in z direction in a discrite way


def pointz_plot(dis, last_point):
    for i in range(dis+1):
        ops.node(last_point+i, 20, 7, -6+i)
        # print (f'the point is defined for the {last_point+i} tag as {ops.nodeCoord(last_point+i)}')


# function for to plot the point in y direction for the pier
def point_y1_plot(dis, last_point):
    for i in range(dis+1):
        ops.node(last_point+i, 20, i, -7.09)
        # print (f'the point is defined for the {last_point+i} tag as {ops.nodeCoord(last_point+i)}')


# function for to plot the point in y direction for the pier
def point_y2_plot(dis, last_point):
    for i in range(dis+1):
        ops.node(last_point+i, 20, i, 7.09)
        # print (f'the point is defined for the {last_point+i} tag as {ops.nodeCoord(last_point+i)}')


# plot the element for the elastic element in x direction
def elex_elastic(start, end, Area, E_mod, G_mod, Jxx, Iy, Iz, transfTag):
    for i in range(end-start):
        ops.element('elasticBeamColumn', 1000+start+i, start+i,
                    start+i+1, Area, E_mod, G_mod, Jxx, Iy, Iz, transfTag)
        # print(f'element with tag {1000+start+i} is defined between element {ops.eleNodes(1000+start+i)}')

# plot the element for the elastic element in z direction


def elez_elastic(start, end, Area, E_mod, G_mod, Jxx, Iy, Iz, transfTag, beamZ_IDTransf_S, beamZ_IDTransf_E):
    for i in range(end-start):
        if i == 0:
            ops.element('elasticBeamColumn', 1000+start+i, start+i, start +
                        i+1, Area, E_mod, G_mod, Jxx, Iy, Iz, beamZ_IDTransf_S)
            # print(f'element with tag {1000+start+i} is defined between element {ops.eleNodes(1000+start+i)} hh')
            continue
        if i == 13:
            ops.element('elasticBeamColumn', 1000+start+i, start+i, start +
                        i+1, Area, E_mod, G_mod, Jxx, Iy, Iz, beamZ_IDTransf_E)
            # print(f'element with tag {1000+start+i} is defined between element {ops.eleNodes(1000+start+i)} hh')
            continue

        ops.element('elasticBeamColumn', 1000+start+i, start+i,
                    start+i+1, Area, E_mod, G_mod, Jxx, Iy, Iz, transfTag)
        # print(f'element with tag {1000+start+i} is defined between element {ops.eleNodes(1000+start+i)}')

# plot the element for the elastic element in y direction for first pier


def eley_elastic(start, len, column_IDTransf, column_IDTransf_R, integrationTag):
    for i in range(len):
        if i == 6:
            ops.element('forceBeamColumn', 1000+start+i, start+i,
                        start+i+1, column_IDTransf_R, integrationTag)
            # print(f'element with tag {1000+start+i} is defined between element {ops.eleNodes(1000+start+i)} hh')
            continue
        ops.element('forceBeamColumn', 1000+start+i, start+i,
                    start+i+1, column_IDTransf, integrationTag)
        # print(f'element with tag {1000+start+i} is defined between element {ops.eleNodes(1000+start+i)}')


def mass_node(rho, len, start, area):
    m = 1*rho*area
    for i in range(len+1):
        if i == 0 or i == len:
            ops.mass(start+i, m/2, m/2, m/2, 0, 0, 0)
            # print(f'mass m/2= {m/2} is defined for node{start+i}')
        else:
            ops.mass(start+i, m, m, m, 0, 0, 0)
            # print(f'mass m= {m} is defined for node{start+i}')


# Assign actual mass to the load for the gravity analysis
def mass_node_G(rho, len, start, area):
    m = 1*rho*area*9.81
    for i in range(len+1):
        if i == 0 or i == len:
            ops.load(start+i, 0, -m/2, 0, 0, 0, 0)
            # print(f'mass for gravity m/2= {m/2} is defined for node{start+i}')
        else:
            ops.load(start+i, 0, -m, 0, 0, 0, 0)
            # print(f'mass for gravity m= {m} is defined for node{start+i}')
