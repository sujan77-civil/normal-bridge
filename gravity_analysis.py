# define the function for the gravity analysis of the model too calculate the static deflection and reaction force
import openseespy.opensees as ops
import opsvis as opsv
import matplotlib.pyplot as plt


def gravity_analysis():
    ops.constraints('Plain')
    ops.numberer('Plain')
    ops.system('BandGen')
    ops.algorithm('Linear')
    ops.integrator('LoadControl', 0.1)
    ops.analysis('Static')
    ops.analyze(1)
    # opsv.plot_defo(sfac=False, nep=17, unDefoFlag=1, fmt_defo={'color': 'blue', 'linestyle': 'solid', 'linewidth': 1.2, 'marker': '', 'markersize': 1}, fmt_undefo={'color': 'green', 'linestyle': (0, (1, 5)), 'linewidth': 1.2, 'marker': '', 'markersize': 1}, fmt_defo_faces={'alpha': 0.5, 'edgecolors': 'k', 'linewidths': 1}, fmt_undefo_faces={'alpha': 0.5, 'edgecolors': 'g', 'facecolors': 'w', 'linestyles': 'dotted', 'linewidths': 1}, interpFlag=1, endDispFlag=0, fmt_nodes={'color': 'red', 'linestyle': 'None', 'linewidth': 1.2, 'marker': 's', 'markersize': 6}, Eo=0, az_el=(-60.0, 30.0), fig_wi_he=False, fig_lbrt=False, node_supports=True, ax=False)
    # opsv.section_force_diagram_3d('My', sfac=1.0, nep=17, fmt_secforce1={'color': 'blue', 'dash_capstyle': 'butt', 'dash_joinstyle': 'round', 'linestyle': 'solid', 'linewidth': 2.0, 'marker': '', 'markersize': 1, 'solid_capstyle': 'round', 'solid_joinstyle': 'round'}, fmt_secforce2={'color': 'blue', 'dash_capstyle': 'butt', 'dash_joinstyle': 'round', 'linestyle': 'solid', 'linewidth': 1.0, 'marker': '', 'markersize': 1, 'solid_capstyle': 'round', 'solid_joinstyle': 'round'}, ref_vert_lines=True, end_max_values=False, dir_plt=0, node_supports=True, ax=False, alt_model_plot=0)
