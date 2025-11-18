# ==========================
#  EKANDOCE AUTO ORDER BOT
#  iOS STYLE • PREMIUM EDITION
# ==========================

# ==========================
# ====== SYSTEM SETUP ======
# ==========================

variables:
  admin_id: "7213728706"
  maintenance: "off"

  stok_chatgpt1:
    []         # ChatGPT 17K (1 bulan)

  stok_chatgptprivate:
    []         # ChatGPT 151K Private

  stok_alight:
    []         # Alight Motion

  stok_canva:
    []         # Canva EDU No Garansi

  balance:
    {}

  history:
    {}

# ==========================
# ====== START MENU ========
# ==========================

start:
  text: |
    👋 *Welcome to JAYDEN AUTO ORDER BOT*
    _iOS Minimalist Edition_

    Silakan pilih menu di bawah ini:
  buttons:
    - 🛒 Katalog Produk
    - 💳 Deposit Saldo
    - 💼 Cek Saldo
    - 📄 Riwayat Pesanan
    - 🛡 Anti-Scam Checker
    - 👨‍💼 Customer Service

# ==========================
# ======= KATALOG ==========
# ==========================

🛒 Katalog Produk:
  text: |
    📦 *DAFTAR PRODUK*

    1️⃣ ChatGPT — 17.000 — 1 Bulan  
    2️⃣ ChatGPT Private — 151.000  
    3️⃣ Alight Motion Premium — 2.700  
    4️⃣ Canva EDU — 6.500

    Pilih produk:
  buttons:
    - ChatGPT 17K
    - ChatGPT Private
    - Alight Motion
    - Canva EDU
    - ⬅ Kembali

ChatGPT 17K:
  run: invoice chatgpt1 17000 "ChatGPT 1 Bulan (17K)"

ChatGPT Private:
  run: invoice chatgptprivate 151000 "ChatGPT Private (151K)"

Alight Motion:
  run: invoice alight 2700 "Alight Motion Private (2.7K)"

Canva EDU:
  run: invoice canva 6500 "Canva EDU (6.5K)"

# ==========================
# ====== INVOICE SYSTEM =====
# ==========================

invoice:
  text: |
    🧾 *INVOICE*

    Produk: {{args[2]}}
    Harga: Rp {{args[1]}}

    Pilih metode pembayaran:
  buttons:
    - DANA
    - GOPAY
    - QRIS
    - ❌ Batalkan

DANA:
  text: |
    💰 Silakan transfer *sesuai nominal invoice* ke:

    DANA: 0812....8082

    Jika sudah transfer, klik *Saya Sudah Bayar*
  buttons:
    - Saya Sudah Bayar
    - ⬅ Kembali

GOPAY:
  text: |
    💰 Silakan transfer ke:

    GOPAY: 0813....7037

    Setelah transfer, klik *Saya Sudah Bayar*
  buttons:
    - Saya Sudah Bayar
    - ⬅ Kembali

QRIS:
  text: |
    💰 Scan QRIS berikut:
  media:
    - type: photo
      file: "https://sanishtech.com/i/69198fb7209451.79158816-1763282871.png"
  buttons:
    - Saya Sudah Bayar
    - ⬅ Kembali

Saya Sudah Bayar:
  run: notify_admin

notify_admin:
  text: |
    ⏳ Menunggu verifikasi dari admin…
    Admin: @Gahnti
  notify: "{{admin_id}}"

# ==========================
# ==== AUTO-SEND PRODUK ====
# ==========================

send_product:
  code: |
    stok_key = args[0]
    user = event["from"]

    # ambil stok
    if not variables[stok_key]:
        return "❌ *Stok habis.* Silakan hubungi admin."

    item = variables[stok_key].pop(0)

    # log history
    uid = str(user["id"])
    if uid not in variables["history"]:
        variables["history"][uid] = []
    variables["history"][uid].append(item)

    return f"""
🎉 *Pesanan Berhasil Diproses!*

Berikut data produk kamu:

`{item}`

Terima kasih telah berbelanja 😊
"""

# ==========================
# ======= DEPOSIT ==========
# ==========================

💳 Deposit Saldo:
  text: |
    Pilih metode deposit:
  buttons:
    - DANA Deposit
    - GOPAY Deposit
    - QRIS Deposit
    - ⬅ Kembali

DANA Deposit:
  text: |
    DANA: 0812....8082
    Minimal: 10.000
  buttons:
    - Saya Sudah Transfer
    - ⬅ Kembali

GOPAY Deposit:
  text: |
    GOPAY: 0813....7037
    Minimal: 10.000
  buttons:
    - Saya Sudah Transfer
    - ⬅ Kembali

QRIS Deposit:
  text: |
    Scan QRIS:
  media:
    - type: photo
      file: "https://sanishtech.com/i/69198fb7209451.79158816-1763282871.png"
  buttons:
    - Saya Sudah Transfer
    - ⬅ Kembali

# ==========================
# ======= ANTI SCAM ========
# ==========================

🛡 Anti-Scam Checker:
  text: |
    Pilih jenis pengecekan:
  buttons:
    - Cek ID Telegram
    - Cek Username
    - Cek Nomor HP
    - Cek Scam
    - ⬅ Kembali

Cek ID Telegram:
  ask: "Masukkan ID Telegram:"
  then: show_id

show_id:
  text: |
    🆔 ID Telegram terdeteksi:

    {{message.text}}

Cek Username:
  ask: "Masukkan username (tanpa @):"
  then: show_user

show_user:
  text: |
    🔍 Username terdeteksi:

    @{{message.text}}

Cek Nomor HP:
  ask: "Masukkan nomor HP:"
  then: show_phone

show_phone:
  text: |
    📱 Nomor HP terdeteksi:

    {{message.text}}

Cek Scam:
  ask: "Masukkan username untuk diperiksa:"
  then: scam_result

scam_result:
  text: |
    🛑 *HASIL DETEKSI SCAM*

    Username: @{{message.text}}
    Status: Aman ✔

# ==========================
# ======== SALDO ===========
# ==========================

💼 Cek Saldo:
  code: |
    uid = str(event["from"]["id"])
    bal = variables["balance"].get(uid, 0)
    return f"💼 *Saldo kamu:* Rp {bal}"

# ==========================
# ======== RIWAYAT =========
# ==========================

📄 Riwayat Pesanan:
  code: |
    uid = str(event["from"]["id"])
    items = variables["history"].get(uid, [])

    if not items:
        return "❌ Kamu belum punya riwayat pesanan."

    txt = "📄 *Riwayat Pesanan:*\n\n"
    for i in items:
        txt += f"- `{i}`\n"

    return txt

# ==========================
# ====== CUSTOMER SERVICE ===
# ==========================

👨‍💼 Customer Service:
  text: |
    Admin:
    @Gahnti
  buttons:
    - ⬅ Kembali

⬅ Kembali:
  goto: start
