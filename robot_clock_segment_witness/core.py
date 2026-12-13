
def run(data):
    samples, limit = data["ticks"],data["max_gap"]
    if not isinstance(samples,list) or len(samples)>100000 or type(limit) is not int or limit<1:
        raise ValueError("tick series")
    if any(type(n) is not int or abs(n)>10**18 for n in samples):
        raise ValueError("ticks")
    boundaries = []
    segment = 0
    for position,(before,after) in enumerate(zip(samples,samples[1:]),start=1):
        delta = after-before
        if delta < 0:
            segment += 1
            status = "clock_reset"
        elif delta == 0:
            status = "duplicate_timestamp"
        elif delta > limit:
            status = "cadence_gap"
        else:
            continue
        boundaries.append(dict(index=position,delta=delta,segment=segment,status=status))
    return {"segments":segment+1 if samples else 0,"boundaries":boundaries}
