import os
import json
from datetime import datetime
from openai import OpenAI
from notion_client import Client
from dotenv import load_dotenv

# =====================================================================
# BƯỚC 1: TỰ ĐỘNG ĐỌC FILE BẢO MẬT .ENV THEO ĐƯỜNG DẪN TUYỆT ĐỐI
# =====================================================================
current_directory = os.path.dirname(os.path.abspath(__file__))
env_path = os.path.join(current_directory, '.env')
load_dotenv(dotenv_path=env_path)

openai_client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
notion = Client(auth=os.environ.get("NOTION_TOKEN"))
NOTION_PAGE_ID = os.environ.get("NOTION_PAGE_ID")

# =====================================================================
# BƯỚC 2: CƠ SỞ DỮ LIỆU ĐẦY ĐỦ 11 THÀNH PHỐ MỸ ĐĂNG CAI WORLD CUP 2026
# =====================================================================
US_HOST_CITIES_DATABASE = {
    "Houston": [
        {"name": "Marriott Marquis Houston", "category": "Hotels & Lodging", "notes": "Texas-shaped lazy river pool. Safe area. Requires physical passport and card deposit hold."},
        {"name": "The Pit Room", "category": "Restaurants & Dining", "notes": "Authentic Texas BBQ. Busy daytime lines. 18% counter tipping expected."},
        {"name": "Cidercade Houston", "category": "Nightlife & Attractions", "notes": "275+ arcade games. Strictly 21+ only after 8:00 PM. Hard ID checks at door."},
        {"name": "Space Center Gift Shop", "category": "Souvenirs & Shopping", "notes": "Official NASA flight gear and space souvenirs. Texas sales tax (8.25%) added at register."}
    ],
    "Dallas": [
        {"name": "Omni Las Colinas Hotel", "category": "Hotels & Lodging", "notes": "Close to rapid transit lanes. High security guest card lockouts applied."},
        {"name": "Pecan Lodge", "category": "Restaurants & Dining", "notes": "Famous Deep Ellum BBQ. Cashless venue. Closes immediately when daily meat runs out."},
        {"name": "Texas Live!", "category": "Nightlife & Attractions", "notes": "Massive sports entertainment hub right next to AT&T Stadium. Vibrant night vibe."},
        {"name": "Wild Bill's Western Store", "category": "Souvenirs & Shopping", "notes": "Authentic custom cowboy hats and Texas boots. Premium shopping sector."}
    ],
    "New York / New Jersey": [
        {"name": "W Hoboken", "category": "Hotels & Lodging", "notes": "Easy access to MetLife stadium via NJ Transit trains. Major high-end tourist hub."},
        {"name": "Katz's Delicatessen", "category": "Restaurants & Dining", "notes": "Historic NYC venue. High density queues. Cash-only policy warning. Hold your ticket!"},
        {"name": "Times Square Fan Zone", "category": "Nightlife & Attractions", "notes": "Massive outdoor watch parties. Heavy police presence, very safe. Crowded night transit."},
        {"name": "Grand Central Terminal Shops", "category": "Souvenirs & Shopping", "notes": "Premium NYC-branded merchandise, transit logs, and local artisan gifts."}
    ],
    "Los Angeles": [
        {"name": "The Westin Bonaventure", "category": "Hotels & Lodging", "notes": "Iconic downtown LA hotel. High security checks. Always carry a physical passport."},
        {"name": "Guelaguetza", "category": "Restaurants & Dining", "notes": "Authentic Oaxacan food hub. High density tourist demand. Cashless venue. 18%+ tipping customary."},
        {"name": "Santa Monica Pier", "category": "Nightlife & Attractions", "notes": "Beautiful sunset day vibe, crowded tourist paths. Heavy local police patrols."},
        {"name": "LA Originals Shop", "category": "Souvenirs & Shopping", "notes": "Official Los Angeles street culture fashion, local art, and West Coast souvenirs."}
    ],
    "Miami": [
        {"name": "JW Marriott Turnberry", "category": "Hotels & Lodging", "notes": "Premium tourist resort. Safe area. Heavy credit card hold security deposit required."},
        {"name": "Joe's Stone Crab", "category": "Restaurants & Dining", "notes": "World-famous seafood. Massive wait times. 20% standard tipping expected."},
        {"name": "Wynwood Walls", "category": "Nightlife & Attractions", "notes": "Outdoor art district, vibrant day/night transition. Safe inside, stay highly alert outside."},
        {"name": "Bayside Marketplace", "category": "Souvenirs & Shopping", "notes": "Open-air waterfront shopping with extensive Miami-themed gifts and beach souvenirs."}
    ],
    "Atlanta": [
        {"name": "The Westin Peachtree Plaza", "category": "Hotels & Lodging", "notes": "73-story skyscraper hotel in Downtown Atlanta. Walking distance to Mercedes-Benz Stadium."},
        {"name": "The Varsity", "category": "Restaurants & Dining", "notes": "World's largest drive-in restaurant. Famous fast food. Fast lines, cash and card accepted."},
        {"name": "Georgia Aquarium", "category": "Nightlife & Attractions", "notes": "Massive indoor marine attraction. Safe day environment. Advanced ticket booking mandatory."},
        {"name": "Peachtree Center Market", "category": "Souvenirs & Shopping", "notes": "Local Georgia peach treats, Atlanta sports team gear, and southern artisan crafts."}
    ],
    "San Francisco / Bay Area": [
        {"name": "Hilton Santa Clara", "category": "Hotels & Lodging", "notes": "Right next to Levi's Stadium. High security during match weeks. Passport required."},
        {"name": "San Pedro Square Market", "category": "Restaurants & Dining", "notes": "Vibrant open-air food hall with local California cuisine. High tech cashless ordering systems."},
        {"name": "San Jose Downtown District", "category": "Nightlife & Attractions", "notes": "Active nightlife, bars, and craft breweries. Use light rail transit lines directly to stadium gates."},
        {"name": "Ferry Building Marketplace", "category": "Souvenirs & Shopping", "notes": "Artisan California sourdough bread, local chocolates, and high-end Bay Area souvenirs."}
    ],
    "Seattle": [
        {"name": "Silver Cloud Hotel Stadium", "category": "Hotels & Lodging", "notes": "Located directly across from Lumen Field. Extremely safe, heavy game-day foot traffic."},
        {"name": "Pike Place Chowder", "category": "Restaurants & Dining", "notes": "World-famous seafood chowder. Incredible day lines. 15-20% counter tipping optional but expected."},
        {"name": "Chihuly Garden and Glass", "category": "Nightlife & Attractions", "notes": "Stunning illuminated glass art next to Space Needle. Beautiful evening photography spot."},
        {"name": "Simply Seattle", "category": "Souvenirs & Shopping", "notes": "Best spot for Seattle sports jerseys, local coffee beans, and Pacific Northwest gifts."}
    ],
    "Philadelphia": [
        {"name": "Live! Casino & Hotel Philadelphia", "category": "Hotels & Lodging", "notes": "Located directly in the South Philadelphia Stadium Complex. Secure perimeter locks."},
        {"name": "Geno's Steaks", "category": "Restaurants & Dining", "notes": "24/7 famous Philly cheesesteak hub. Fast lines. Cash-only policy at counter. Order fast!"},
        {"name": "Center City Nightlife District", "category": "Nightlife & Attractions", "notes": "Historic bars and clubs. Safe inside, take standard metro rail precautions at late hours."},
        {"name": "Reading Terminal Market", "category": "Souvenirs & Shopping", "notes": "Massive historic market with Amish crafts, local foods, and classic Philadelphia souvenirs."}
    ],
    "Kansas City": [
        {"name": "The Westin Kansas City at Crown Center", "category": "Hotels & Lodging", "notes": "Connected to local entertainment centers. Safe area, secure transit hubs nearby."},
        {"name": "Joe's Kansas City Bar-B-Que", "category": "Restaurants & Dining", "notes": "Located inside a gas station. Legendary KC BBQ. Massive wait times. Closes Sundays."},
        {"name": "Power & Light District", "category": "Nightlife & Attractions", "notes": "Massive 9-block open-air entertainment sector. Extremely loud and vibrant night vibe. 21+ strictly enforced."},
        {"name": "Country Club Plaza Shops", "category": "Souvenirs & Shopping", "notes": "High-end Spanish-architecture shopping district with local KC heart clothing and artisan goods."}
    ],
    "Boston": [
        {"name": "Renaissance Boston Patriot Place", "category": "Hotels & Lodging", "notes": "Located directly inside the Gillette Stadium shopping complex. Hard card holds enforced."},
        {"name": "Redwing Diner", "category": "Restaurants & Dining", "notes": "Classic New England clam shacks near Foxborough transit lines. Great day atmosphere."},
        {"name": "Patriot Place Nightlife", "category": "Nightlife & Attractions", "notes": "Local sports bars and live music venues. Safe corporate perimeter. Trains back to Boston leave strictly on time."},
        {"name": "Faneuil Hall Marketplace", "category": "Souvenirs & Shopping", "notes": "Historic downtown Boston marketplace with extensive Boston clothing, history maps, and local gifts."}
    ]
}
# =====================================================================
# BƯỚC 3: HÀM GỌI AI PHÂN TÍCH SÂU (NÂNG CẤP ĐỘ DÀI & ĐỘ DÀY THÔNG TIN)
# =====================================================================
def process_city_data(city_name, raw_venues):
    """
    Ép AI phân tích cực kỳ chi tiết, kéo dài thời lượng kịch bản âm thanh 
    lên 60-90 giây để chứa nhiều thông tin giá trị cho du khách.
    """
    system_instruction = (
        "You are an elite US Travel Data Engineer. Your job is to transform raw business data into an exhaustive digital guide. "
        "Categorize into: Hotels & Lodging, Restaurants & Dining, Nightlife & Attractions, and Souvenirs & Shopping. "
        "Provide extensive details for each venue: Exact operational hours, Day vs Night safety transitions, and calculated reliability ratings. "
        "You MUST include deep American cultural guidelines: granular tipping percentages (15%, 18%, 20%), "
        "strict US physical passport identification laws for nightlife entry, sales tax added at checkout, and stadium clear-bag policy alerts."
    )
    
    prompt = f"""
    Analyze the following comprehensive raw dataset for {city_name}:
    {json.dumps(raw_venues, indent=2)}
    
    Output a JSON object with exactly two keys:
    1. 'notion_markdown': An exhaustive, highly scannable bilingual layout (English & Español) optimized for mobile screens. 
       Organize clearly by headings. Include a note at the top advising international fans to use mobile browser translation.
    2. 'english_voice_script': A massive, highly detailed, professional 90-second voice narration script in AMERICAN ENGLISH for short-form media.
       (CRITICAL: Deliver an elongated script packed with valuable tips. Plain spoken words only. No bracketed cues or sound labels).
    """
    
    response = openai_client.chat.completions.create(
        model="gpt-4o",
        response_format={"type": "json_object"},
        messages=[{"role": "system", "content": system_instruction}, {"role": "user", "content": prompt}],
        temperature=0.5
    )
    return json.loads(response.choices[0].message.content)

# =====================================================================
# BƯỚC 4: HÀM XUẤT AUDIO KHÔNG BỊ TRÙNG LẶP
# =====================================================================
def generate_voiceover(text_script, file_path):
    with openai_client.with_streaming_response.audio.speech.create(
        model="tts-1", voice="onyx", input=text_script
    ) as response:
        response.stream_to_file(file_path)

# =====================================================================
# BƯỚC 5: ĐẨY DỮ LIỆU LÊN NOTION THEO KHỐI AN TOÀN
# =====================================================================
def push_to_notion(city_name, markdown_content):
    try:
        max_chunk_size = 1800
        text_chunks = [markdown_content[i:i+max_chunk_size] for i in range(0, len(markdown_content), max_chunk_size)]
        
        notion.blocks.children.append(
            block_id=NOTION_PAGE_ID,
            children=[{"object": "block", "type": "heading_1", "heading_1": {"rich_text": [{"type": "text", "text": {"content": f"🇺🇸 LIVE USA HUB: {city_name}"}}]}}]
        )
        for chunk in text_chunks:
            notion.blocks.children.append(
                block_id=NOTION_PAGE_ID,
                children=[{"object": "block", "type": "paragraph", "paragraph": {"rich_text": [{"type": "text", "text": {"content": chunk}}], "color": "default"}}]
            )
        print(f"-> Notion Dashboard updated for: {city_name}")
    except Exception as e:
        print(f"-> Notion Sync Error on {city_name}: {e}")

# =====================================================================
# UPDATED STEP 6: DYNAMIC RUNTIME ENGINE WITH DAILY FRESH CONTEXT
# =====================================================================
if __name__ == "__main__":
    timestamp = datetime.now().strftime("%d_%m_%Y_%Hh%M")
    session_folder_name = f"Guide_Session_{timestamp}"
    session_folder_path = os.path.join(current_directory, session_folder_name)
    os.makedirs(session_folder_path, exist_ok=True)
    
    print("======================================================")
    print("🚀 DYNAMIC 11-CITY WORLD CUP AI AUTOPILOT ACTIVE")
    print("======================================================\n")
    
    # 💥 DEFINE TODAY'S LIVE VARIABLE CONTEXT (Change this daily!)
    # You can change these lines every morning to catch whatever is currently viral!
    todays_live_news = {
        "Houston": "Extremely hot summer weather today. Huge delays on METRORail Red Line due to crowd surge. Local hotels strictly enforcing a 4 PM check-in.",
        "Dallas": "Heavy rainstorms expected around Arlington. AT&T Stadium roof will be closed. Uber surge pricing is hitting $120 near Texas Live!",
        "New York / New Jersey": "Massive post-match concert tonight at Times Square. Trains from Penn Station to MetLife are running every 5 minutes.",
        "Los Angeles": "Traffic gridlock on the I-405 highway. Fans advised to take shuttle buses from Santa Monica directly to SoFi Stadium.",
        "Miami": "High humidity warnings. Wynwood Walls area crowded with soccer fan watch parties. Credit card networks experiencing brief local outages.",
        "Atlanta": "MARTA rail lines running smoothly. High security bag checks at Mercedes-Benz Stadium gates. No large backpacks allowed.",
        "San Francisco / Bay Area": "Levi's Stadium area is completely cashless. Bring Apple Pay or credit cards. Light rail transit is the cheapest route.",
        "Seattle": "Heavy evening fog. Pike Place market area is highly packed with international fans. Souvenir shops running low on official jerseys.",
        "Philadelphia": "Philly cheesesteak hubs near Center City are seeing 2-hour wait times. NJ transit connections delayed.",
        "Kansas City": "Power & Light District requires physical IDs for entry after 6 PM. Huge local BBQ event happening outdoors.",
        "Boston": "Special event commuter trains to Gillette Stadium are completely sold out for tonight. Rideshares are the only fallback."
    }
    
    for city, static_baseline_data in US_HOST_CITIES_DATABASE.items():
        print(f"Processing live dynamic logs for target market: {city}...")
        try:
            # Fetch today's unique context modifier
            current_day_context = todays_live_news.get(city, "Normal match day operations.")
            
            # Combine the permanent city database locations with today's live breaking updates
            combined_ai_payload = {
                "permanent_venues": static_baseline_data,
                "todays_breaking_context": current_day_context
            }
            
            # Request the uniquely tailored script
            output = process_city_data(city, combined_ai_payload)
            
            notion_md = output.get('notion_markdown', '')
            voice_script = output.get('english_voice_script', '')
            
            if isinstance(notion_md, dict): notion_md = json.dumps(notion_md, indent=2, ensure_ascii=False)
            if isinstance(voice_script, dict): voice_script = json.dumps(voice_script, indent=2, ensure_ascii=False)
            
            clean_name = city.lower().replace(" ", "").replace("/", "")
            
            notion_file_path = os.path.join(session_folder_path, f"draft_notion_{clean_name}.txt")
            voice_file_path = os.path.join(session_folder_path, f"draft_voice_{clean_name}.txt")
            audio_file_path = os.path.join(session_folder_path, f"voice_{clean_name}.mp3")
            
            with open(notion_file_path, "w", encoding="utf-8") as f: f.write(notion_md)
            with open(voice_file_path, "w", encoding="utf-8") as f: f.write(voice_script)
            
            generate_voiceover(voice_script, audio_file_path)
            push_to_notion(city, notion_md)
            print(f"✨ Successfully deployed original unique assets for {city}!\n")
            
        except Exception as city_error:
            print(f"❌ Failed processing target sector {city}: {city_error}\n")
            
    print("======================================================")
    print("🎉 ALL 11 NATIONWIDE DESTINATIONS OVERHAULED WITH FRESH SCRIPTS!")
    print("======================================================")
