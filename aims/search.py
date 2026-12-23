def search_by_title(items, keyword):
    """Trả về các DVD có tiêu đề chứa từ khóa, giữ nguyên thứ tự ban đầu."""
    return [dvd for dvd in items if keyword in dvd.title]
