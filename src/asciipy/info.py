from importlib.metadata import metadata


def get_package_info() -> str:
    meta = metadata("asciipy")

    urls = meta.get_all("Project-URL") or []
    homepage = None
    for url in urls:
        if url.startswith("Homepage,"):
            homepage = url.split(",")[1].strip()
            break

    info_list: list[str] = []
    info_list.append("=" * 40)
    info_list.append(f"Package:  {meta.get('Name')}")
    info_list.append(f"Version:  {meta.get('Version')}")
    info_list.append(f"Summary:  {meta.get('Summary', 'No description provided')}")
    info_list.append(f"Authors:  {meta.get('Author-email', 'Not specified')}")
    info_list.append(f"Homepage:  {homepage}")
    info_list.append("=" * 40)

    return "\n".join(info_list)
