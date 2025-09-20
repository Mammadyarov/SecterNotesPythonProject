import tkinter
from tkinter import messagebox
import base64

def encode(key, clear):
    enc = []
    for i in range(len(clear)):
        key_c = key[i % len(key)]
        enc_c = chr((ord(clear[i]) + ord(key_c)) % 256)
        enc.append(enc_c)
    return base64.urlsafe_b64encode("".join(enc).encode()).decode()

def decode(key, enc):
    dec = []
    enc = base64.urlsafe_b64decode(enc).decode()
    for i in range(len(enc)):
        key_c = key[i % len(key)]
        dec_c = chr((256 + ord(enc[i]) - ord(key_c)) % 256)
        dec.append(dec_c)
    return "".join(dec)
#button
def savebutton():
    input_label=entry_title.get()
    input_text=text_secret.get("1.0","end")
    input_masterkey=entry_masterkey.get()
    if len(input_label)==0 or len(input_text)==0 or len(input_masterkey)==0:
        messagebox.showinfo(title="Error",message="Please enter all info.")
    else:
        message_encrypted=encode(input_masterkey,input_text)

        try:
            with open("secret_notes.txt", "a") as data_file:
                data_file.write(f"\n{input_label}\n{message_encrypted}\n")

        except FileNotFoundError:
            with open("secret_notes.txt", "w") as data_file:
                data_file.write(f"\n{input_label}\n{message_encrypted}\n")
        finally:
            entry_title.delete(0, tkinter.END)
            text_secret.delete("1.0", tkinter.END)
            entry_masterkey.delete(0, tkinter.END)

def decodebutton():
    message_encrypted = text_secret.get("1.0", "end-1c")
    input_masterkey = entry_masterkey.get()
    if len(message_encrypted) == 0 or len(input_masterkey) == 0:
        messagebox.showinfo(title="Error", message="Please enter all info.")
    else:
        try:
            decrypted_message = decode(input_masterkey, message_encrypted)
            text_secret.delete("1.0", tkinter.END)
            text_secret.insert("1.0", decrypted_message)
        except :
            messagebox.showinfo(title="Error", message="Please enter encrypted text!.")


window=tkinter.Tk()
window.title("Secret Notes")
window.minsize(height=800, width=350)


#image
image= tkinter.PhotoImage(file="secret.png")
image_label = tkinter.Label( image=image)
image_label.pack()
#label
label_title= tkinter.Label( text="Enter Your Title", font=("Arial", 10,"bold"))
label_title.pack()
entry_title= tkinter.Entry(width=35)
entry_title.pack()
label_secret= tkinter.Label( text="Enter Your Secret", font=("Arial", 10, "bold"))
label_secret.pack()
text_secret=tkinter.Text(width=35,height=15)
text_secret.pack()
label_masterkey=tkinter.Label(text="Enter Your Key", font=("Arial", 10, "bold"))
label_masterkey.pack()
entry_masterkey=tkinter.Entry(width=35)
entry_masterkey.pack()



save_button=tkinter.Button(text="Save & Encryption",command=savebutton)
save_button.pack()
decryption_button=tkinter.Button(text="Decrypt",command=decodebutton)
decryption_button.pack()




window.mainloop()