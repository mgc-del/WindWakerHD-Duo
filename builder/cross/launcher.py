import os, sys, subprocess
from pathlib import Path
from tkinter import Tk, filedialog, messagebox, ttk
from queue import Queue, Empty
from threading import Thread

def main():
    root = Tk()
    root.title('Wind Waker HD · Duo Builder')
    root.geometry('580x330')
    root.minsize(480,310)
    pane = ttk.Frame(root,padding=22)
    pane.pack(fill='both',expand=True)
    ttk.Label(pane,text='Wind Waker HD',font=('Segoe UI',20,'bold')).pack(anchor='w')
    ttk.Label(pane,text='Experimental Windows builder   /   USA Wii U release').pack(anchor='w',pady=6)
    progress = ttk.Progressbar(pane, maximum=100)
    progress.pack(fill='x',pady=12)
    label = ttk.Label(pane,text='Select an extracted game. Your files stay on this computer.',wraplength=440)
    label.pack(anchor='w')
    from tkinter import BooleanVar
    light = BooleanVar()
    check = ttk.Checkbutton(pane,text='Lightweight IPA (transfer files separately)',variable=light)
    check.pack(anchor='w',pady=12)
    events = Queue()
    def run(cmd):
        try:
            with subprocess.Popen(cmd, stdout=subprocess.PIPE,stderr=subprocess.STDOUT,
                                  encoding='utf-8',errors='replace') as p:
                for line in p.stdout:
                    print(line.rstrip(),flush=True)
                    events.put(line.strip())
            events.put(p.returncode)
        except Exception as error:
            events.put(str(error))
            events.put(1)
    def update():
        try:
            while True:
                event = events.get_nowait()
                if isinstance(event,int):
                    button.config(state='normal')
                    check.config(state='normal')
                    root.protocol('WM_DELETE_WINDOW', root.destroy)
                    if event:
                        messagebox.showerror('Build stopped','See the console for details. Keep logs private.')
                    else:
                        progress['value'] = 100
                        messagebox.showinfo('IPA verified','Sign the IPA before sideloading. Keep it private.')
                    return
                if event.startswith('Compiled '):
                    i,n = event.split()[1].split('/')
                    progress['value'] = 95*int(i)/int(n)
                if event:
                    label.config(text=event[-112:])
        except Empty:
            root.after(120,update)
    def start():
        game = filedialog.askdirectory(title='Choose the folder containing code, content and meta')
        if not game: return
        dest = filedialog.askdirectory(title='Where should the personal IPA be saved?')
        if not dest: return
        button.config(state='disabled')
        check.config(state='disabled')
        root.protocol('WM_DELETE_WINDOW',lambda: messagebox.showinfo('Building','Keep this window open until packaging finishes.'))
        progress['value'] = 0
        label.config(text='Checking files and build tools…')
        cmd = [sys.executable,'-X','utf8','-u',str(Path(__file__).with_name('windows.py')),game,dest]
        if light.get(): cmd.append('--light')
        Thread(target=run,args=(cmd,),daemon=True).start()
        root.after(120,update)
    button = ttk.Button(pane,text='Choose game and build…',command=start)
    button.pack(anchor='w')
    root.mainloop()

if __name__ == '__main__':
    main()
