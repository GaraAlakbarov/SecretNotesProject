import base64
from tkinter import *
from tkinter import messagebox

def encode(key, clear):
    enc = []
    for i in range(len(clear)):
        key_c = key[i % len(key)]
        enc_c = chr((ord(clear[i]) + ord(key_c)) % 256)
        enc.append(enc_c)
    return base64.urlsafe_b64encode("".join(enc).encode()).decode()

def decode(key, enc):
    enc = enc.strip()
    if len(enc) % 4 != 0:
        enc += "=" * (4 - (len(enc) % 4))
    try:
        decoded_bytes = base64.urlsafe_b64decode(enc)
    except Exception as e:
        # base64 hatası varsa daha açıklayıcı ver
        raise ValueError("Base64 decode failed: " + str(e))
    enc_str = decoded_bytes.decode(errors="replace")
    dec = []
    for i in range(len(enc_str)):
        key_c = key[i % len(key)]
        dec_c = chr((256 + ord(enc_str[i]) - ord(key_c)) % 256)
        dec.append(dec_c)
    return "".join(dec)


def save_and_encrypt_notes():
    title = title_entry.get().strip()
    message = input_text.get("1.0", END).rstrip("\n")
    master_secret = master_secret_input.get()

    if len(title) == 0 or len(message) == 0 or len(master_secret) == 0:
        messagebox.showerror(title="Error!", message="Please give all info.")
        return

    message_encrypted = encode(master_secret, message)
    try:
        with open("mysecret.txt", "a", encoding="utf-8") as data_file:
            data_file.write(f"\n{title}\n{message_encrypted}\n")
    except Exception as e:
        messagebox.showerror(title="File Error", message=str(e))
        return
    finally:
        title_entry.delete(0, END)
        master_secret_input.delete(0, END)
        # Text widget için doğru delete indeksi:
        input_text.delete("1.0", END)


def decrypted_notes():
    message_encrypted = input_text.get("1.0", END).strip()
    master_secret = master_secret_input.get()

    if len(message_encrypted) == 0 or len(master_secret) == 0:
        messagebox.showerror(title="ERROR", message="Please give all info")
        return

    try:
        decrypted_message = decode(master_secret, message_encrypted)
        input_text.delete("1.0", END)
        input_text.insert("1.0", decrypted_message)
    except ValueError as e:
        messagebox.showerror(title="Decode Error", message=str(e))
    except Exception:
        messagebox.showerror(title="Error", message="Decryption failed. Check your key and encrypted text.")


# ----- GUI -----
Font = ("Verdana", 20, "normal")
window = Tk()
window.title("Secret Notes")
window.config(padx=30, pady=30)

# Eğer resim yoksa bu satırı kaldırabilirsin
try:
    photo = PhotoImage(file="2978183.png")
    photo_label = Label(image=photo)
    photo_label.pack()
except Exception:
    pass

title_info_label = Label(text="Enter Your Title", font=Font)
title_info_label.pack()

title_entry = Entry(width=30)
title_entry.pack()

input_info_label = Label(text="Enter Your Secret Notes", font=Font)
input_info_label.pack()

input_text = Text(width=50, height=25)
input_text.pack()

master_secret_label = Label(text="Enter Your Key", font=Font)
master_secret_label.pack()

master_secret_input = Entry(width=30, show="*")
master_secret_input.pack()

save_button = Button(text="Save & Encrypt", command=save_and_encrypt_notes)
save_button.pack()

decrypt_button = Button(text="Decrypt", command=decrypted_notes)
decrypt_button.pack()

window.mainloop()
