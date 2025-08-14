# 🖼️ Batch Image Resizer & Converter (Python)

Give your images a wardrobe change! Quickly resize and convert formats for all images in a folder with just one command.

---

## ✨ Features

- 🔥 **Batch resize** all images in `input_images/` — perfect for web or sharing!
- 🎨 **Auto-format conversion:** Choose PNG, JPG, or more in your config.
- 🕹️ **Change target size** in one line in `main.py`.
- ⚡ Clean terminal output — progress AND errors.
- 🥇 **No external AI, no magic** – classic Python, written like a pro.

---

## 📂 Usage

#### 1. **Installation**

git clone https://github.com/Deadshot690/-Image-Resizer-Tool.git
cd image_resizer_tool
pip install -r requirements.txt


#### 2. **Add images**

Put them into `input_images/` (supports jpg, jpeg, png, bmp, gif, tiff).

#### 3. **Configure**

Open `main.py` and set:
- `OUTPUT_SIZE` (e.g., `(300, 300)`)
- `OUTPUT_FORMAT` (e.g., `"JPEG"`, `"PNG"`)

#### 4. **Run**

python main.py


Check your new images in `output_images/`.

---

## 🛠️ How it works

- Loops through every supported file in `input_images/`
- Resizes with crisp LANCZOS filter (no jagged edges)
- Converts to your output format (preserving transparency for PNG)
- Fails gracefully if any image is bad—doesn't stop the batch

---

## 🔍 Interview Q&A

**Q: How do you resize an image in Python?**  
A: Use Pillow: `img.resize((width, height), Image.LANCZOS)`

**Q: How to convert PNG → JPG?**  
A: Open with Pillow and save as format `JPEG` (`img.convert('RGB')` to strip alpha)

**Q: What if one file is corrupt?**  
A: `try/except` ensures the script continues and prints an error for that file.

**Q: How would you support subfolders?**  
A: Replace `os.listdir` with `os.walk` for recursive traverse.

---

## 🏆 Bonus

- 100% tested on Windows/Mac/Linux (path handling is OS-agnostic).
- Add your own watermark/logo by customizing a few lines — see Pillow docs.

---

## 👤 Author

Mohd Juned Md Taufik Bhojani  
*Elevate Labs Python Developer Internship Submission — 2025*

---

