import google.generativeai as genai
from datetime import datetime
import re

genai.configure(api_key="Your API KEY")
model = genai.GenerativeModel('gemini-2.5-flash')

def calculate_numerology(dob):
    """Calculate Life Path, Destiny, Soul Urge from DOB"""
    date = datetime.strptime(dob, "%Y-%m-%d")
    
    # Life Path Number
    def reduce_num(n):
        while n > 9 and n not in [11, 22, 33]:
            n = sum(int(d) for d in str(n))
        return n
    
    life_path = reduce_num(date.year) + reduce_num(date.month) + reduce_num(date.day)
    life_path = reduce_num(life_path)
    
    return life_path

def find_Zodiac(dob):
    date=datetime.strptime(dob,"%Y-%m-%d")

    zodiac = ""

    if date.month==1:
        if date.day>=20:
            zodiac="Aquarius"
        else:
            zodiac="Capricorn"
    
    elif date.month==2:
        if date.day>=19:
            zodiac="Pisces"
        else : 
            zodiac="Aquarius"

    elif date.month==3:
        if date.day>=21:
            zodiac="Aries"
        else : 
            zodiac="Pisces"

    elif date.month==4:
        if date.day>=20:
            zodiac="Taurus"
        else : 
            zodiac="Aries"

    elif date.month==5:
        if date.day>=21:
            zodiac="Gemini"
        else : 
            zodiac="Taurus"

    elif date.month==6:
        if date.day>=21:
            zodiac="Cancer"
        else : 
            zodiac="Gemini"

    elif date.month==7:
        if date.day>=23:
            zodiac="Leo"
        else : 
            zodiac="Gemini"


    elif date.month==8:
        if date.day>=23:
            zodiac="Virgo"
        else : 
            zodiac="Leo"

    elif date.month==9:
        if date.day>=23:
            zodiac="Libra"
        else : 
            zodiac="Virgo"

    elif date.month==10:
        if date.day>=23:
            zodiac="Scorpio"
        else : 
            zodiac="Libra"

    elif date.month==11:
        if date.day>=22:
            zodiac="Sagittarius"
        else : 
            zodiac="Scorpio"

    elif date.month==12:
        if date.day>=22:
            zodiac="Capricorn"
        else : 
            zodiac="Sagittarius"

    else:
        zodiac="Invalid Date"
    return zodiac


Zodiac_Traits = {

    "Aries" : ["FIRE","bold","energetic","courageous","passionate","confident","leader","determined","Impulsive", "aggressive"," impatient", "reckless", "short-tempered"],
    "Taurus": ["EARTH","Patient","reliable", "stubborn", "practical", "loyal", "stable","Stubborn", "possessive", "materialistic", "inflexible", "conservative"],
    "Gemini":["AIR","Curious","adaptable", "communicative", "intellectual", "witty", "versatile","Inconsistent", "superficial", "indecisive", "anxious", "unreliable"],
    "Cancer":["WATER","Nurturing", "intuitive", "emotional", "protective", "sympathetic", "family-oriented","Overly sensitive", "moody", "defensive", "clingy", "manipulative"],
    "Leo":["Fire","Creative", "confident", "generous", "dramatic", "charismatic", "leader","Arrogant", "prideful", "self-centered", "attention-seeking", "stubborn"],
    "Virgo":["EARTH","Analytical", "practical", "meticulous", "modest","intelligent", "diligent","Overly critical", "perfectionist", "anxious", "pessimistic", "fussy"],
    "Libra":["AIR","Diplomatic", "harmonious", "indecisive", "fair", "charming", "social","Indecisive", "people-pleaser", "superficial", "avoids conflict", "vain"],
    "Scorpio":["WATER","Intense", "resourceful", "secretive", "powerful", "passionate", "intuitive","Secretive","jealous", "resentful", "destructive", "manipulative"],
    "Sagittarius":["FIRE","Adventurous", "optimistic", "philosophical", "honest", "freedom-loving", "generous","Overconfident", "tactless", "irresponsible", "impatient", "scattered"],
    "Capricorn":["EARTH","Disciplined", "ambitious", "responsible", "cautious", "practical", "wise","Cold","pessimistic", "stubborn", "overly serious", "detached"],
    "Aquarius":["AIR","Innovative", "independent", "humanitarian", "aloof", "intellectual", "progressive","Aloof", "detached", "unpredictable", "stubborn", "unemotional"],
    "Pisces":["WATER","Compassionate", "imaginative", "artistic", "intuitive", "empathetic", "spiritual","Overly sensitive", "escapist", "idealistic", "gullible", "indecisive"]

   }

# def get_numerology_prediction(life_path):

#     """Get AI prediction for numerology number"""
#     prompt = """
#     Analyze Life Path Number {life_path} in numerology.
#     Provide:
#     1. Personality traits
#     2. Career strengths  
#     3. Relationship patterns
#     4. Famous people with this number
    
#     Keep response under 200 words, structured format.
#     """
    
#     response = model.generate_content(prompt)
#     return response.text


def get_zodiac_prediction(zodiac,traits,life_path):

    """Get AI prediction for Zodiac Sign"""
    prompt = f"""
    Analyze Zodiac Sign {zodiac} and {traits} along with Life Path Number {life_path} in Astrology.
    Provide:
    1. Personality traits
    2. Career strengths  
    3. Relationship patterns
    4. Famous people with Similar Zodiac and Lifepath
    5. Provide weekness also
    
    Keep response under 400 words, structured format.
    Explain everything in bullet points 

    """
    
    response = model.generate_content(prompt)
    return response.text

def find_similar_people(zodiac,life_path):
    """AI search for famous people with same Astrology and Numerology"""
    prompt = f"""
    List 5 famous people (historical/current) with Life Path Number {life_path} and Zodiac with {zodiac}.
    Include: Name, DOB, profession, why they match this Astrology and Numerology.
    Format as bullet points.
    """
    
    response = model.generate_content(prompt)
    return response.text
# Main app
dob = input("Enter DOB (YYYY-MM-DD): ")  # ex: 2002-05-15
life_path = calculate_numerology(dob)
Zodiac = find_Zodiac(dob)
Traits = Zodiac_Traits[Zodiac]

print(f"\n🎯 Your Life Path Number: {life_path}")
print(f"\n Your Zodiac Sign : {Zodiac} , {Traits}") # Check Traits
print("\n📊 Personality & Prediction:")
print(get_zodiac_prediction(Zodiac,Traits,life_path))
print("\n⭐ Famous People Match:")
print(find_similar_people(Zodiac,life_path))
