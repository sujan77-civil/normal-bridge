import openseespy.opensees as ops
import opsvis as opsv
import matplotlib.pyplot as plt

# define the function to plot the eigen value upto the given mode number 4


def mode_analysis(eigen_num):
    ops.eigen(eigen_num)
    ops.modalProperties('-print', '-file', 'ModalReport.txt', '-unorm')
    for i in range(eigen_num):
        opsv.plot_mode_shape(i+1, endDispFlag=0)
