#!/usr/bin/env python3
"""TCP port scanner."""
import sys,socket,concurrent.futures
def scan(host,port,timeout=1):
    try:
        s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        s.settimeout(timeout); r=s.connect_ex((host,port)); s.close()
        return port,r==0
    except: return port,False
def main():
    if "--demo" in sys.argv:
        host="127.0.0.1"; ports=range(1,1025)
    else:
        host=sys.argv[1]
        if len(sys.argv)>2:
            if '-' in sys.argv[2]:
                a,b=sys.argv[2].split('-'); ports=range(int(a),int(b)+1)
            else: ports=[int(p) for p in sys.argv[2].split(',')]
        else: ports=range(1,1025)
    print(f"Scanning {host}...")
    open_ports=[]
    with concurrent.futures.ThreadPoolExecutor(max_workers=100) as ex:
        futures={ex.submit(scan,host,p):p for p in ports}
        for f in concurrent.futures.as_completed(futures):
            port,is_open=f.result()
            if is_open: open_ports.append(port)
    for p in sorted(open_ports):
        try: svc=socket.getservbyport(p)
        except: svc="unknown"
        print(f"  {p}/tcp open ({svc})")
    print(f"\n{len(open_ports)} open ports found")
if __name__=="__main__": main()
