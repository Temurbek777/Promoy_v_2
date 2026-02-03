import subprocess

def get_wifi_strength():
    """Bu funksiya Kompyuter WiFi darajasini oladi va ko'rsatadi"""

    try:
        output = subprocess.check_output(
            ["iwconfig"],
            stderr=subprocess.DEVNULL
        ).decode()

        if "no wireless" in output.lower():
            return 0

        for line in output.split("\n"):
            if "Link Quality" in line:
                quality = line.split("Link Quality=")[1].split(" ")[0]
                current, total = quality.split("/")
                percent = int(current) / int(total) * 100

                if percent > 80:
                    return 4
                elif percent > 60:
                    return 3
                elif percent > 40:
                    return 2
                elif percent > 20:
                    return 1
                else:
                    return 0
    except Exception:
        return 0

    return 0
