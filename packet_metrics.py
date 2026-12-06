import argparse
def loss(sent: int,received: int) -> float|None:
    if sent<0 or received<0 or received>sent: raise ValueError("Invalid packet counts")
    return round(100*(sent-received)/sent,2) if sent else None
def main():
    p=argparse.ArgumentParser();p.add_argument("sent",type=int);p.add_argument("received",type=int)
    a=p.parse_args();print({"loss_pct":loss(a.sent,a.received)})
if __name__=="__main__": main()
