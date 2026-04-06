import multiprocessing
import time

Render = ['Render_High', 'Render_Medium']

def ProsesRender(NamaFrame):
    time.sleep(2) 
    Rendering = multiprocessing.current_process().name
    CoreId = Rendering.split('-')[-1] 
    TotalCore = f"Core-{CoreId}"
    
    print(f"[{TotalCore}] sedang merender {NamaFrame}")
    return f"Selesai_{NamaFrame}"

if __name__ == '__main__':
    TotalFrame = [
        "Frame 1", "Frame 2", "Frame 3", "Frame 4",
        "Frame 5", "Frame 6", "Frame 7", "Frame 8",
        "Frame 9", "Frame 10", "Frame 11", "Frame 12"
    ]
    
    print(f"Status: Mendistribusikan {len(TotalFrame)} data ke 4 Core CPU...\n")
    
    WaktuMulai = time.time()
    with multiprocessing.Pool(processes=4) as pool:
        HasilRender = pool.map(ProsesRender, TotalFrame)
        
    WaktuSelesai = time.time()
    print(f"\nProses Selesai dalam: {WaktuSelesai - WaktuMulai:.2f} detik")