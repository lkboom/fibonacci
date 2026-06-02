import PySimpleGUI as sg

layout = []

ante = 0
atual = 1
placeholder = 0

while True:
    
    if ante == 0:
        ante += 1
    else:
        placeholder = atual
        atual += ante
        ante = placeholder

    layout.append([sg.Text(str(atual))])

    if atual >= 800:
        break

window = sg.Window('Título', layout)
while True:
    event, values = window.read()
    if event == sg.WINDOW_CLOSED or event == "Quit":
        break
window.close()