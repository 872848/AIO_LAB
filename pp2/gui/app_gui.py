import tkinter as tk
from tkinter import ttk, messagebox
from pp2.simulation.monte_carlo import pi_monte_carlo_seq, pi_monte_carlo_mp, adaptive_monte_carlo
from pp2.intelligence.aie import monte_carlo_advice
import threading

def _run_seq_and_report(n, out_var, advice_var):
    res = pi_monte_carlo_seq(n)
    out_var.set(f"pi ≈ {res['pi']:.6f} (n={res['n']}) time={res['time']:.3f}s")
    advice = monte_carlo_advice(res)
    advice_var.set('; '.join(advice))

def _run_mp_and_report(n, out_var, advice_var):
    res = pi_monte_carlo_mp(n)
    out_var.set(f"pi ≈ {res['pi']:.6f} (n={res['n']}) proc={res['processes']} time={res['time']:.3f}s")
    advice = monte_carlo_advice(res)
    advice_var.set('; '.join(advice))

def run_gui():
    root = tk.Tk()
    root.title('AIO-LAB (skeleton)')
    root.geometry('620x320')

    # Frame for Monte Carlo
    mc_frame = ttk.LabelFrame(root, text='Monte Carlo (π)')
    mc_frame.pack(padx=10, pady=10, fill='x')

    ttk.Label(mc_frame, text='Samples (N):').grid(column=0, row=0, sticky='w')
    n_var = tk.IntVar(value=100000)
    n_entry = ttk.Entry(mc_frame, textvariable=n_var, width=12)
    n_entry.grid(column=1, row=0, sticky='w', padx=5)

    out_var = tk.StringVar(value='Result will appear here')
    advice_var = tk.StringVar(value='Advice will appear here')

    def run_seq():
        try:
            n = int(n_var.get())
        except Exception as e:
            messagebox.showerror('Invalid N', str(e))
            return
        threading.Thread(target=_run_seq_and_report, args=(n,out_var,advice_var), daemon=True).start()

    def run_mp():
        try:
            n = int(n_var.get())
        except Exception as e:
            messagebox.showerror('Invalid N', str(e))
            return
        threading.Thread(target=_run_mp_and_report, args=(n,out_var,advice_var), daemon=True).start()

    ttk.Button(mc_frame, text='Run sequential', command=run_seq).grid(column=2, row=0, padx=5)
    ttk.Button(mc_frame, text='Run multiprocessing', command=run_mp).grid(column=3, row=0, padx=5)

    ttk.Label(mc_frame, textvariable=out_var).grid(column=0, row=1, columnspan=4, sticky='w', pady=6)
    ttk.Label(mc_frame, textvariable=advice_var, foreground='blue').grid(column=0, row=2, columnspan=4, sticky='w')

    # Exit button
    ttk.Button(root, text='Quit', command=root.destroy).pack(side='bottom', pady=8)

    root.mainloop()
