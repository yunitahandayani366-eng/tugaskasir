def promo( total_belanja, status):
    if status == "member":
        return total_belanja * 0.15
    else:
        return total_belanja * 0.05
    def pembayaran(total_belanja, status, uang_bayar):
        potongan = promo(total_belanja, status)
        total_bayar = total_belanja - potongan
        kembalian = uang_bayar - total_bayar