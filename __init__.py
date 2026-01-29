import os
import folder_paths

if "checkpoints" in folder_paths.folder_names_and_paths:
    CHECKPOINTS_DEV_PATH = os.path.join(
        folder_paths.models_dir,
        "_dev_checkpoints",
    )
    SYMLINK_CHECKPOINTS = os.path.join(
        folder_paths.models_dir,
        "checkpoints",
        "_dev",
    )
    os.makedirs(SYMLINK_CHECKPOINTS, exist_ok=True)
    if not os.path.exists(CHECKPOINTS_DEV_PATH):
        os.symlink(SYMLINK_CHECKPOINTS, CHECKPOINTS_DEV_PATH)

    folder_paths.add_model_folder_path("checkpoints", CHECKPOINTS_DEV_PATH)


if "diffusion_models" in folder_paths.folder_names_and_paths:

    DIFFUSION_DEV_PATH = os.path.join(
        folder_paths.models_dir,
        "_dev_diffusion_models",
    )
    SYMLINK_DIFFUSION = os.path.join(
        folder_paths.models_dir,
        "diffusion_models",
        "_dev",
    )
    os.makedirs(SYMLINK_DIFFUSION, exist_ok=True)
    if not os.path.exists(DIFFUSION_DEV_PATH):
        os.symlink(SYMLINK_DIFFUSION, DIFFUSION_DEV_PATH)
    
    folder_paths.add_model_folder_path("diffusion_models", DIFFUSION_DEV_PATH)


print(folder_paths.folder_names_and_paths["checkpoints"])
print(folder_paths.folder_names_and_paths["diffusion_models"])

NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}

