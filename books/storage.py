import os
from django.core.files.storage import FileSystemStorage
from books.utils.secure_upload import BLOCKED_EXTENSIONS


class SafeFileSystemStorage(FileSystemStorage):
    """Defense in depth (F02): no stored file keeps a dangerous or inner extension (evil.php.pdf)."""

    def get_valid_name(self, name):
        name = super().get_valid_name(name)
        root, ext = os.path.splitext(name)
        root = root.replace(".", "_")
        ext = ext.lower()
        if ext in BLOCKED_EXTENSIONS:
            root, ext = root + ext.replace(".", "_"), ".bin"
        return root + ext
