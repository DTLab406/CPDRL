import matplotlib.pyplot as plt
import numpy as np
import matplotlib
matplotlib.use('TkAgg')


def gantt(plt_item, machine_num=8):
    color_set = ['red', 'Aqua', 'yellow', 'orange', 'green', 'mediumslateblue', 'purple',
                 'pink', 'navajowhite', 'Thistle', 'SlateBlue', 'RoyalBlue', 'blue',
                 'floralwhite', 'ghostwhite', 'goldenrod', 'moccasin', 'navy', 'sandybrown']

    for Machine_id in range(len(plt_item)):
        for span in plt_item[Machine_id]:
            product_category = span[0]
            Start_time = span[1]
            End_time = span[2]
            plt.barh(Machine_id+1, width=End_time - Start_time, height=0.8, left=Start_time, color=color_set[Machine_id], edgecolor='black')
            plt.text(x=Start_time + ((End_time - Start_time) / 2), y=Machine_id+0.8, s=str(product_category), rotation=90)

    plt.yticks(np.arange(1, machine_num + 1), np.arange(1, machine_num + 1))
    plt.ylabel("machine", fontproperties='Times New Roman')
    plt.xlabel("time", fontproperties='Times New Roman')
    plt.show()
