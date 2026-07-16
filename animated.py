import time
scan=['|','/','-','\\']

for i in range(10):
    print("\rScanning",scan[i%len(scan)],end="",flush=True)
    time.sleep(0.2)
print()

full="█"
empty="░"
        
for i in range(11):
        percent=i*10
        print(f"\r{full*i}{empty*(10-i)} {percent}%",end="", flush=True)
        time.sleep(0.1)
print()