import requests
import json

# =============================================
# KONFIGURASI — ISI BAGIAN INI
# =============================================
API_KEY      = "PriJRzXBs0yAOT7vJd89Z0b8d9tViUYq0WIRo5Vpu1oa7PtBZXlKaGJHY2lPaUpTVXpJMU5pSXNJbXRwWkNJNkluTnBaeTB5TURJeExUQTNMVEV6VkRFNE9qVXhPalE1V2lJc0luUjVjQ0k2SWtwWFZDSjkuZXlKaGRXUWlPaUpTYjJKc2IzaEpiblJsY201aGJDSXNJbWx6Y3lJNklrTnNiM1ZrUVhWMGFHVnVkR2xqWVhScGIyNVRaWEoyYVdObElpd2lZbUZ6WlVGd2FVdGxlU0k2SWxCeWFVcFNlbGhDY3pCNVFVOVVOM1pLWkRnNVdqQmlPR1E1ZEZacFZWbHhNRmRKVW04MVZuQjFNVzloTjFCMFFpSXNJbTkzYm1WeVNXUWlPaUl4T0RNeU5qYzROeklpTENKbGVIQWlPakUzTnpZMU5qVXdOVGNzSW1saGRDSTZNVGMzTmpVMk1UUTFOeXdpYm1KbUlqb3hOemMyTlRZeE5EVTNmUS5EWi05UHFzY1VaeUMxVlJnQmhRbWt1eTRIVEpUWHd6OVQ2SXdzTjY5Q1ZOcDl1MFpTcHAyY0JXd2VodmhYYkwtMjhMeHdENXIwQzNUM0tHbHpyNnhPbXQwXzlSY0ljR3JWOVJBX1BwNE9aMzl2LXFLVDV1RDdLM25PSVAyVWpLUXdXeTE3bm85WjlsS1BTc1BFSHE4bFBTQ2NicjhDQTVkd0VtZjJvTkxyeWpfYmlvQzBQR0RqTzQ1am9ZV0pYMUZCcUtrLW82MktMTmhudEhfNXpLX1hJaEFnWlhfYU5qUnlqSWdEZFlfUWh1dWJidXpteTFBQmZJRWdKYlZvMWdNOERhdnBoaFAyb0ZwTGtvLXM5UklKQzhPdGNqLTBldzlGaVIwNk9lQmF4Rm9ZdmhGTGE5Z1R3N2RKQW5oRHBsMUpzVGU5S3VmTFhfUldnOWRRWVdkdmc="   # API Key dari Roblox Creator Hub
UNIVERSE_ID  = 9528087856             # Universe ID game kamu (bukan Place ID)
# =============================================

BASE_URL = f"https://apis.roblox.com/datastores/v1/universes/{UNIVERSE_ID}/standard-datastores"

HEADERS = {
    "x-api-key": API_KEY
}

def list_all_datastores(prefix: str = "", limit: int = 100) -> list:
    """
    Mengambil semua DataStore dari suatu Universe ID.
    Mendukung pagination otomatis via nextPageCursor.
    """
    all_datastores = []
    cursor = None

    print(f"\n🔍 Mengambil semua DataStore untuk Universe ID: {UNIVERSE_ID}\n")
    print("-" * 50)

    while True:
        params = {
            "prefix": prefix,
            "limit": limit,
        }
        if cursor:
            params["cursor"] = cursor

        response = requests.get(BASE_URL, headers=HEADERS, params=params)

        if response.status_code == 200:
            data = response.json()
            datastores = data.get("datastores", [])
            all_datastores.extend(datastores)

            # Tampilkan DataStore yang ditemukan di halaman ini
            for ds in datastores:
                name         = ds.get("name", "N/A")
                created_time = ds.get("createdTime", "N/A")
                print(f"  📦 DataStore : {name}")
                print(f"     Dibuat    : {created_time}")
                print()

            # Cek apakah ada halaman berikutnya
            cursor = data.get("nextPageCursor")
            if not cursor:
                break  # Tidak ada lagi data

        elif response.status_code == 401:
            print("❌ ERROR 401: API Key tidak valid atau tidak punya izin 'List DataStores'.")
            print("   Pastikan permission sudah diaktifkan di Roblox Creator Hub.")
            break

        elif response.status_code == 403:
            print("❌ ERROR 403: Akses ditolak. Periksa izin API Key kamu.")
            break

        elif response.status_code == 404:
            print("❌ ERROR 404: Universe ID tidak ditemukan. Periksa kembali Universe ID.")
            break

        else:
            print(f"❌ ERROR {response.status_code}: {response.text}")
            break

    return all_datastores


def main():
    results = list_all_datastores(prefix="", limit=100)

    print("-" * 50)
    print(f"\n✅ Total DataStore ditemukan: {len(results)}")

    # Simpan hasil ke file JSON (opsional)
    if results:
        with open("datastores_result.json", "w") as f:
            json.dump(results, f, indent=2)
        print("💾 Hasil disimpan ke: datastores_result.json")


if __name__ == "__main__":
    main()