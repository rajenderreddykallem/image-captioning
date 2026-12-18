# Image captioning with BLIP

Generate text captions for images with the pretrained BLIP model from Hugging Face. The project starts with a script that captions one image, then adds a Gradio web app for uploading images and a tool that captions every image on a web page. It runs locally on a CPU, with no API keys needed.

## Files, in learning order

| File | What it teaches |
|---|---|
| `image_cap.py` | Load BLIP, open an image, generate and decode a caption |
| `hello_gradio.py` | Turn a Python function into a web page |
| `captioner.py` | Reusable captioning function; loads the model once |
| `image_captioning_app.py` | Web app: upload an image, get a caption |
| `url_captioner.py` | Find the images on a web page with BeautifulSoup and caption them all |

## Run (PowerShell, from this folder)

The environment `my_env` is already set up. Calling its Python directly means you don't have to activate it.

```powershell
.\my_env\Scripts\python.exe image_cap.py
```

```powershell
.\my_env\Scripts\python.exe image_cap.py "C:\path\to\photo.jpg"
```

```powershell
.\my_env\Scripts\python.exe hello_gradio.py
```

```powershell
.\my_env\Scripts\python.exe image_captioning_app.py
```

The Gradio scripts print an address (normally http://127.0.0.1:7860). Press Ctrl+C to stop.

### Caption a web page

To try it on the local test page, start a server in one terminal:

```powershell
.\my_env\Scripts\python.exe -m http.server 8000 --bind 127.0.0.1 --directory images
```

Then, in a second terminal:

```powershell
.\my_env\Scripts\python.exe url_captioner.py http://127.0.0.1:8000/
```

The results go to `captions.txt`. You can give any web page address instead.

## Debug

- **VS Code:** open this folder, install the Python extension, set a breakpoint, press F5 and pick a configuration. For the web page one, start the test server first.
- **Terminal:** `.\my_env\Scripts\python.exe -m pdb image_cap.py` (`n` next line, `s` step in, `p caption` print a value, `q` quit).

## Set up again from scratch

Needs Python 3.10 to 3.12.

```powershell
py -3.12 -m venv my_env
```

```powershell
.\my_env\Scripts\python.exe -m pip install -r requirements.txt
```

On Linux or macOS:

```bash
pip3 install virtualenv
virtualenv my_env
source my_env/bin/activate
pip install -r requirements.txt
python3 image_cap.py
```

## Good to know

- Photos in `images/` are not committed to git. After cloning, put your own `.jpg` files there (`sample1.jpg` is the default for `image_cap.py`). The web app lists them as examples, and `images/index.html` is the test page for `url_captioner.py`.
- The `resume_download` FutureWarning is harmless.
- The model is cached after the first download.
- This is the small "base" BLIP model, so captions are short and general.
