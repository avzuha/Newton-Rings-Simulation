import numpy as np
import matplotlib.pyplot as plt

def generate_newton_rings(wavelength_nm=550.0, R_mm=1000.0, size_mm=10.0, pixels=1200, save_path=None):
    wavelength = wavelength_nm * 1e-9
    R = R_mm * 1e-3
    half_size = size_mm * 1e-3

    x = np.linspace(-half_size, half_size, pixels)
    y = np.linspace(-half_size, half_size, pixels)
    X, Y = np.meshgrid(x, y)
    r = np.sqrt(X*2 + Y*2)

    arg = np.pi * (r**2) / (wavelength * R)
    intensity = np.sin(arg)**2
    intensity = (intensity - intensity.min()) / (intensity.max() - intensity.min() + 1e-12)

    plt.figure(figsize=(6,6), dpi=100)
    im = plt.imshow(intensity, origin='lower',
                    extent=[-size_mm/2, size_mm/2, -size_mm/2, size_mm/2])
    plt.xlabel('x (mm)')
    plt.ylabel('y (mm)')
    plt.title(f"Newton's rings — λ={wavelength_nm} nm, R={R_mm} mm, field={size_mm} mm")
    plt.gca().set_aspect('equal', 'box')
    plt.colorbar(im, label='Normalized intensity')
    plt.tight_layout()

    if save_path:
        plt.imsave(save_path, intensity)
        print(f"Saved image to: {save_path}")
try:
    inp_wl = input("Wavelength in nm (default 550): ").strip()
    inp_R = input("Radius of curvature R in mm (default 1000): ").strip()
    inp_size = input("Display field (side length) in mm (default 10): ").strip()
    inp_pixels = input("Image resolution in pixels (default 1200): ").strip()
    inp_save = input("Optional filename to save (e.g. rings.png) or press Enter to skip: ").strip()

    wavelength_nm = float(inp_wl) if inp_wl else 550.0
    R_mm = float(inp_R) if inp_R else 1000.0
    size_mm = float(inp_size) if inp_size else 10.0
    pixels = int(inp_pixels) if inp_pixels else 1200
    save_path = inp_save if inp_save else None

    generate_newton_rings(wavelength_nm=wavelength_nm, R_mm=R_mm, size_mm=size_mm, pixels=pixels, save_path=save_path)

except Exception as e:
    print("Error reading inputs or generating pattern:", e)
    print("Running example with default parameters...")
    generate_newton_rings(
