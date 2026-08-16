import qrcode

# Your GitHub Pages link
url = "https://chaitragowda26.github.io/FriendshipQR/"

# Generate QR code
qr = qrcode.make(url)

# Save QR code image
qr.save("friendship_qr.png")

print("✅ QR code generated and saved as friendship_qr.png")
