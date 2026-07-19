import qrcode

links = {
    "linkedin": "https://www.linkedin.com/in/ayan-ambesh/",
    "github": "https://github.com/AYAN-AMBESH",
    "telegram" :"https://t.me/joinvhat/AmwdvEAc48xN_P0xRaR",
}

for name, url in links.items():
    qr = qrcode.QRCode(version=1, box_size=10, border=4)
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    filename = f"qr_{name}.png"
    img.save(filename)
    print(f"Saved {filename} for {url}")
