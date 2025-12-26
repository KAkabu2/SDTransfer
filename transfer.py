import os
import shutil

def _confirm(prompt: str) -> bool:
    """Ask the user to confirm an action on the console.

    Returns True for yes, False otherwise.
    """
    try:
        resp = input(f"{prompt} [y/N]: ").strip().lower()
    except Exception:
        return False
    return resp in ("y", "yes")

def take_from_SD(source_dir, destination_dir, confirm: bool = True, confirm_each_file: bool = False):
    '''copy contents from source dir to destination

    Parameters:
    - confirm: if True, ask before starting the operation
    - confirm_each_file: if True, ask before copying each file
    '''
    if confirm:
        ok = _confirm(f"Copy files from '{source_dir}' to '{destination_dir}'?")
        if not ok:
            return False

    for root, dirs, files in os.walk(source_dir):
        # preserve directory structure relative to source_dir
        rel_root = os.path.relpath(root, source_dir)
        dest_root = os.path.join(destination_dir, rel_root) if rel_root != '.' else destination_dir
        os.makedirs(dest_root, exist_ok=True)
        for file in files:
            src_file_path = os.path.join(root, file)
            dest_file_path = os.path.join(dest_root, file)
            if confirm_each_file:
                ok = _confirm(f"Copy '{src_file_path}' to '{dest_file_path}'?")
                if not ok:
                    continue
            shutil.copy2(src_file_path, dest_file_path)
    return True
    
def clear_SD_card(sd_card_path, confirm: bool = True, confirm_each_file: bool = False):
    '''remove all files from the SD card directory

    Parameters mirror those of `take_from_SD`.
    '''
    if confirm:
        ok = _confirm(f"Permanently delete all files under '{sd_card_path}'?")
        if not ok:
            return False

    for root, dirs, files in os.walk(sd_card_path):
        for file in files:
            file_path = os.path.join(root, file)
            if confirm_each_file:
                ok = _confirm(f"Are you sure you want to delete '{file_path}'?")
                if not ok:
                    continue
            os.remove(file_path)
    return True

def send_to_SD(source_dir, destination_dir, confirm: bool = True, confirm_each_file: bool = False):
    ''' copy contents from source dir to destination (mirror of take_from_SD)

    Parameters mirror those of `take_from_SD`.
    '''
    if confirm:
        ok = _confirm(f"Send files from '{source_dir}' to '{destination_dir}'?")
        if not ok:
            return False

    for root, dirs, files in os.walk(source_dir):
        rel_root = os.path.relpath(root, source_dir)
        dest_root = os.path.join(destination_dir, rel_root) if rel_root != '.' else destination_dir
        os.makedirs(dest_root, exist_ok=True)
        for file in files:
            src_file_path = os.path.join(root, file)
            dest_file_path = os.path.join(dest_root, file)
            if confirm_each_file:
                ok = _confirm(f"Send '{src_file_path}' to '{dest_file_path}'?")
                if not ok:
                    continue
            shutil.copy2(src_file_path, dest_file_path)
    return True
    


if __name__ == '__main__':
    pass