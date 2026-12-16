# CS50 Extensions Problem Set   
MIME = input("MIME type: ").strip().lower()


if MIME.endswith(".gif"):
    print("image/gif")

elif MIME.endswith(".jpg") or MIME.endswith(".jped"):
    print("image/jpeg")

elif MIME.endswith(".png"):
    print("image/png")

elif MIME.endswith(".pdf"):
    print("application/pdf")

elif MIME.endswith(".txt"):
    print("text/plain")

elif MIME.endswith(".zip"):
    print("application/zip")

else:
    print("application/octet-stream")

