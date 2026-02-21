from ff import raphael

counter = 0


with open("file.txt", "a", encoding="utf-8") as f:
    for i in raphael:
        try:

            x = i["status"]

            if x.startswith("big"):
                counter += 1

                f.write(str(i) + "\n")
            else:
                pass

        except:
            pass

print(f"Toplam {counter} adet kayıt eklendi.")