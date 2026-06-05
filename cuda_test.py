import importlib, sys

packages = [
    "torch", "torchvision", "monai", "nibabel", "itk", "skimage", "scipy",
    "pandas", "tqdm", "lmdb", "pynrrd", "tensorboard", "gdown",
    "einops", "transformers", "pytorch_ignite", "mlflow", "clearml"
]

for pkg in packages:
    try:
        m = importlib.import_module(pkg)
        v = getattr(m, "__version__", "version attribute missing")
        print(f"{pkg}: {v}")
    except Exception as e:
        print(f"{pkg}: NOT INSTALLED ({e})")
