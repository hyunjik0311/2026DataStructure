import queue

kiosk = queue.Queue()
print(kiosk.qusize())
kiosk.enqueue("김예은")
kiosk.enqueue("고수민")
kiosk.enqueue("정근영")

for i in range(kiosk.size()): #_ 는 인덱스 안쓴다는 의미
    print(i+1, kiosk.get())

for _ in range(1):
    print(kiosk.get()) # 강제 종료 필요