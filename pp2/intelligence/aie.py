"""Adaptive Intelligence Engine (AIE)
Simple decision logic that analyzes experiment results and suggests actions.
This is intentionally small and explainable for demonstration in the project.
"""
def monte_carlo_advice(result):
    # result: dict with keys 'pi','n','time' or history
    advice = []
    final = result.get('final', result)
    pi = final.get('pi') if isinstance(final, dict) else None
    n = final.get('n', None) or final.get('N', None)
    t = final.get('time', None)
    if pi is None:
        advice.append('No numeric pi available')
    else:
        err = abs(pi - 3.141592653589793)
        if err > 1e-2:
            advice.append('Increase N (samples) for better accuracy')
        else:
            advice.append('Accuracy is good.')
    if t and t > 2.0:
        advice.append('Consider enabling multiprocessing to speed up.')
    return advice

def optimization_advice(optim_info):
    advice = []
    iters = optim_info.get('iters', None)
    if iters is None:
        advice.append('No iteration info')
    else:
        if iters > 500:
            advice.append('Optimization took many iterations: try different initial guess or method.')
        else:
            advice.append('Optimization seems efficient.')
    return advice
