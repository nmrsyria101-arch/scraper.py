import requests
import json
import datetime

# رابط القنوات الذي اعطيتني اياه
M3U_SOURCE_URL = "https://gist.githubusercontent.com/yasiralbeatiy/a078d245888ce7eb892e04d120f1420c/raw/a6b268326c30276367a62947e4dc862b1b171410/beinsport.m3u"

def main():
    print("Starting the scraper...")
    
    try:
        # جلب البيانات من الرابط
        response = requests.get(M3U_SOURCE_URL)
        response.raise_for_status()
        lines = response.text.splitlines()
        
        final_channels_list = []
        
        # البحث عن قنوات beIN واستخراجها
        # سنبحث عن أي سطر يحتوي على اسم القناة، ونأخذ الرابط من السطر الذي يليه
        for i, line in enumerate(lines):
            if "#EXTINF" in line and "bein" in line.lower():
                # استخراج اسم القناة من السطر
                # عادة الاسم يكون بعد الفاصلة، مثلا: ...tvg-name="beIN Sports 1",beIN Sports 1
                name_part = line.split(",")[-1].strip()
                
                # التأكد أن السطر التالي موجود وهو الرابط
                if i + 1 < len(lines):
                    stream_url = lines[i+1].strip()
                    
                    # اضافة القناة للقائمة اذا كان الرابط صالحا
                    if stream_url.startswith("http"):
                        final_channels_list.append({
                            "id": len(final_channels_list) + 1,
                            "name": name_part,
                            "stream_url": stream_url,
                            "logo": "https://upload.wikimedia.org/wikipedia/commons/thumb/1/1a/BeIN_Sports_logo.svg/1200px-BeIN_Sports_logo.svg.png"
                        })

        print(f"Found {len(final_channels_list)} channels.")

        # حفظ البيانات في ملف channels.json
        output_data = {
            "updated_at": str(datetime.datetime.now()),
            "total_channels": len(final_channels_list),
            "channels": final_channels_list
        }

        with open("channels.json", "w", encoding="utf-8") as f:
            json.dump(output_data, f, ensure_ascii=False, indent=2)
            
        print("channels.json updated successfully!")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
