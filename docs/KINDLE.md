# Kindle guide

Kindle cannot open an EPUB copied over a USB cable. The EPUB has to be sent through **Send to Kindle**. Amazon converts it to Kindle format automatically and the book appears in your Library.

You do not need to install a font. Kindle has its own Arabic font.

## Method 1: in the browser (easiest)

1. Open [amazon.com/sendtokindle](https://www.amazon.com/sendtokindle) and sign in with the Amazon account used on your Kindle.
2. Drag `Al-Quran-Arab-Latin.epub` onto the upload box, or click to choose the file.
3. Choose your Kindle and send.
4. On the Kindle, make sure WiFi is on, then **Sync**. The book appears in your Library.

The file size limit for this method is 200 MB. This book is only about 0.8 MB.

## Method 2: by email

One-time setup:

1. On Amazon, open **Manage Your Content and Devices**, then **Preferences > Personal Document Settings**.
2. Note your Kindle's **Send to Kindle Email** address (it ends in `@kindle.com`).
3. Under **Approved Personal Document E-mail List**, add the email address you will send from.

Each time you send:

1. Write a new email from an approved address.
2. Attach `Al-Quran-Arab-Latin.epub`. The subject and body can be empty.
3. Send it to the `@kindle.com` address.
4. If Amazon sends a verification email, click the verification button.

The total attachment limit per email is 50 MB.

## Method 3: with the Kindle app on your phone

1. Download the EPUB to your phone.
2. Open the file, choose **Share**, then pick the **Kindle** app.
3. The book is sent to your account's Library and appears on the Kindle after a Sync.

## Method 4: USB cable with Calibre (optional)

Use this only if you cannot use Send to Kindle.

1. Install [Calibre](https://calibre-ebook.com) on your computer.
2. Add the EPUB to Calibre, then use **Convert books** to make an **AZW3** file.
3. Connect the Kindle and copy the `.azw3` file into its `documents` folder.

Calibre can render the Arabic text differently from Send to Kindle. If it looks wrong, go back to Method 1.

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| Email rejected (code E008) | Sender address is not approved | Add it to the Approved Personal Document E-mail List and send again |
| Book does not appear on the Kindle | Not synced yet | Turn on WiFi, then Sync. Also check the Docs section of your Library |
| Arabic text looks odd | Conversion result or font | Try another font in the **Aa** menu. Report it with a photo in Issues |

Note: this book has not been tested on a Kindle yet. How the vowel marks look depends on Amazon's conversion.
