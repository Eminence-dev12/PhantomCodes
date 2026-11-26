

def one_more(lst):
    wthout = []
    for char in lst:
        try:
            if int(char) == int(char):
                wthout.append(int(char))
        except Exception as e:
            pass
    print(wthout)
    missing = 45 - sum(wthout)
    print(missing)
    missing_pos = lst.index("x")
    lst[missing_pos] = missing
    return lst
row1 = input("first row:")
row2 = input("next row: ")
row3 = input("next row: ")
row4 = input("next row: ")
row5 = input("next row: ")
row6 = input("next row: ")
row7 = input("next row: ")
row8 = input("next row: ")
row9 = input("next row: ")
lstrow1 = list(row1)
lstrow2 = list(row2)
lstrow3 = list(row3)
lstrow4 = list(row4)
lstrow5 = list(row5)
lstrow6 = list(row6)
lstrow7 = list(row7)
lstrow8 = list(row8)
lstrow9 = list(row9)
listrow = [lstrow1, lstrow2, lstrow3, lstrow4, lstrow5, lstrow6, lstrow7, lstrow8, lstrow9]
# col1 = []
# col2 = []
# col3 = []
# col4 = []
# col5 = []
# col6 = []
# col7 = []
# col8 = []
# col9 = []
# for i in range(9):
#     col1.append(listrow[i][0])
#     col2.append(listrow[i][1])
#     col3.append(listrow[i][2])
#     col4.append(listrow[i][3])
#     col5.append(listrow[i][4])
#     col6.append(listrow[i][5])
#     col7.append(listrow[i][6])
#     col8.append(listrow[i][7])
#     col9.append(listrow[i][8])
# listcol = [col1, col2, col3, col4, col5, col6, col7, col8, col9]
print(*listrow, sep="\n")
# print(*listcol, sep="\n")
all = listrow

x = True

while x:
    xes =0
    for sublist in all:
        for char in sublist:
            if char.count('x') == 1:
                char = one_more(char)
                xes += 1
    if xes == 0:
        x = False
# char = [1, 2, 3, 4, 5, 6, 7, 8, "x"]
print(*all, sep="\n")






