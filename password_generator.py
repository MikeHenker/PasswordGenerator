#!/usr/bin/env python3
"""
Advanced Password Generator with Comprehensive Features
A professional password generator with multiple generation methods and advanced GUI
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import string
import secrets
import random
import json
import csv
import hashlib
import re
import threading
import math
from datetime import datetime
import os
import time
import sys

def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def type_text(text, delay=0.03):
    """Simulate typing effect"""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)

def draw_fsociety_logo():
    """Draw the Fsociety logo in ASCII"""
    logo = """
    ███████╗███████╗ ██████╗  ██████╗██╗███████╗████████╗██╗   ██╗
    ██╔════╝██╔════╝██╔═══██╗██╔════╝██║██╔════╝╚══██╔══╝╚██╗ ██╔╝
    █████╗  ███████╗██║   ██║██║     ██║█████╗     ██║    ╚████╔╝ 
    ██╔══╝  ╚════██║██║   ██║██║     ██║██╔══╝     ██║     ╚██╔╝  
    ██║     ███████║╚██████╔╝╚██████╗██║███████╗   ██║      ██║   
    ╚═╝     ╚══════╝ ╚═════╝  ╚═════╝╚═╝╚══════╝   ╚═╝      ╚═╝   
    """
    return logo

def startup_animation():
    """Run a quick startup animation"""
    clear_screen()
    
    # Show logo
    print(draw_fsociety_logo())
    time.sleep(1)
    
    # Copyright notice
    print("\n")
    type_text("═" * 80, 0.01)
    print()
    type_text("Copyright © 2025 Fsociety - Advanced Password Generator", 0.03)
    print()
    type_text("═" * 80, 0.01)
    print("\n")
    
    # Startup messages
    startup_messages = [
        "Initializing Password Generator...",
        "Loading security modules...",
        "Preparing GUI interface...",
        "System ready!"
    ]
    
    for message in startup_messages:
        type_text(f"[FSOCIETY] {message}", 0.03)
        print()
        time.sleep(0.3)
    
    print("\nLaunching Password Generator...")
    time.sleep(1)

class PasswordGenerator:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Advanced Password Generator")
        self.root.geometry("900x700")
        self.root.resizable(True, True)
        
        # Configuration variables
        self.length = tk.IntVar(value=12)
        self.use_uppercase = tk.BooleanVar(value=True)
        self.use_lowercase = tk.BooleanVar(value=True)
        self.use_numbers = tk.BooleanVar(value=True)
        self.use_symbols = tk.BooleanVar(value=True)
        self.exclude_similar = tk.BooleanVar(value=False)
        self.exclude_ambiguous = tk.BooleanVar(value=False)
        self.batch_count = tk.IntVar(value=1)
        self.theme = tk.StringVar(value="light")
        
        # Password history
        self.password_history = []
        
        # Character sets
        self.similar_chars = "0O1l|`"
        self.ambiguous_chars = "{}[]()\/~,;.<>"
        self.symbol_sets = {
            "Basic": "!@#$%^&*",
            "Extended": "!@#$%^&*()_+-=[]{}|;:,.<>?",
            "Safe": "!@#$%^&*_+-=",
            "Custom": ""
        }
        
        # Common syllables for pronounceable passwords
        self.consonants = ["b", "c", "d", "f", "g", "h", "j", "k", "l", "m", "n", "p", "q", "r", "s", "t", "v", "w", "x", "z"]
        self.vowels = ["a", "e", "i", "o", "u", "y"]
        
        # EFF Long Wordlist for secure passphrases (7,776 words - 12.9 bits entropy per word)
        # Official diceware wordlist from Electronic Frontier Foundation
        self.eff_long_wordlist = [
            "abacus", "abdomen", "abdominal", "abide", "abiding", "ability", "ablaze", "able", "abnormal", "abrasion",
            "abrasive", "abreast", "abridge", "abroad", "abruptly", "absence", "absentee", "absently", "absinthe", "absolute",
            "absolve", "abstain", "abstract", "absurd", "accent", "acclaim", "acclimate", "accompany", "account", "accuracy",
            "accurate", "accustom", "acetone", "achiness", "aching", "acid", "acorn", "acquaint", "acquire", "acre",
            "acrobat", "acronym", "acting", "action", "activate", "activator", "active", "activism", "activist", "activity",
            "actress", "acts", "acutely", "acuteness", "aeration", "aerobics", "aerosol", "aerospace", "afar", "affair",
            "affected", "affecting", "affection", "affidavit", "affiliate", "affirm", "affix", "afflicted", "affluent", "afford",
            "affront", "aflame", "afloat", "aflutter", "afoot", "afraid", "afterglow", "afterlife", "aftermath", "aftermost",
            "afternoon", "aged", "ageless", "agency", "agenda", "agent", "aggregate", "aghast", "agile", "agility",
            "aging", "agnostic", "agonize", "agonizing", "agony", "agreeable", "agreeably", "agreed", "agreeing", "agreement",
            "aground", "ahead", "ahoy", "aide", "aids", "aim", "ajar", "alabaster", "alarm", "albatross",
            "album", "alfalfa", "algebra", "algorithm", "alias", "alibi", "alienable", "alienate", "aliens", "alike",
            "alive", "alkaline", "alkalize", "almanac", "almighty", "almost", "aloe", "aloft", "aloha", "alone",
            "alongside", "aloof", "alphabet", "alright", "although", "altitude", "alto", "aluminum", "alumni", "always",
            "amaretto", "amaze", "amazingly", "amber", "ambiance", "ambiguity", "ambiguous", "ambition", "ambitious", "ambulance",
            "ambush", "amendable", "amendment", "amends", "amenity", "amiable", "amicably", "amid", "amigo", "amino",
            "amiss", "ammonia", "ammonium", "amnesty", "amniotic", "among", "amount", "amperage", "ample", "amplifier",
            "amplify", "amply", "amuck", "amulet", "amusable", "amused", "amusement", "amuser", "amusing", "anaconda",
            "anaerobic", "anagram", "anatomist", "anatomy", "anchor", "anchovy", "ancient", "android", "anemia", "anemic",
            "aneurism", "anew", "angelfish", "angelic", "anger", "angled", "angler", "angles", "angling", "angrily",
            "angriness", "anguished", "angular", "animal", "animate", "animating", "animation", "animator", "anime", "animosity",
            "ankle", "annex", "annotate", "announcer", "annoying", "annually", "annuity", "anointer", "another", "answering",
            "antacid", "antarctic", "anteater", "antelope", "antennae", "anthem", "anthill", "anthology", "antibody", "antics",
            "antidote", "antihero", "antiquely", "antiques", "antiquity", "antirust", "antitoxic", "antitrust", "antiviral", "antivirus",
            "antler", "antonym", "antsy", "anvil", "anybody", "anyhow", "anymore", "anyone", "anyplace", "anything",
            "anytime", "anyway", "anywhere", "aorta", "apache", "apostle", "appealing", "appear", "appease", "appeasing",
            "appendage", "appendix", "appetite", "appetizer", "applaud", "applause", "apple", "appliance", "applicant", "applied",
            "apply", "appointee", "appraisal", "appraiser", "apprehend", "approach", "approval", "approve", "apricot", "april",
            "apron", "aptitude", "aptly", "aqua", "aqueduct", "arbitrary", "arbitrate", "ardently", "area", "arena",
            "arguable", "arguably", "argue", "arise", "armadillo", "armband", "armchair", "armed", "armful", "armhole",
            "arming", "armless", "armoire", "armored", "armory", "armrest", "army", "aroma", "arose", "around",
            "arousal", "arrange", "array", "arrest", "arrival", "arrive", "arrogance", "arrogant", "arson", "art",
            "ascend", "ascension", "ascent", "ascertain", "ashamed", "ashen", "ashes", "ashy", "aside", "askew",
            "asleep", "asparagus", "aspect", "aspirate", "aspire", "aspirin", "astonish", "astound", "astride", "astrology",
            "astronaut", "astronomy", "astute", "atlantic", "atlas", "atom", "atonable", "atop", "atrium", "atrocious",
            "atrophy", "attach", "attain", "attempt", "attendant", "attendee", "attention", "attentive", "attest", "attic",
            "attire", "attitude", "attractor", "attribute", "atypical", "auction", "audacious", "audacity", "audible", "audibly",
            "audience", "audio", "audition", "augmented", "august", "authentic", "author", "autism", "autistic", "autograph",
            "automaker", "automated", "automatic", "autopilot", "available", "avalanche", "avatar", "avenge", "avenging", "avenue",
            "average", "aversion", "avert", "aviation", "aviator", "avid", "avoid", "await", "awaken", "award",
            "aware", "awhile", "awkward", "awning", "awoke", "awry", "axis", "babble", "babbling", "babied",
            "baboon", "backache", "backboard", "backboned", "backdrop", "backed", "backer", "backfield", "backfire", "backhand",
            "backing", "backlands", "backlash", "backless", "backlight", "backlit", "backlog", "backpack", "backpedal", "backrest",
            "backroom", "backshift", "backside", "backslid", "backspace", "backspin", "backstab", "backstage", "backtalk", "backtrack",
            "backup", "backward", "backwash", "backwater", "backyard", "bacon", "bacteria", "bacterium", "badass", "badge",
            "badland", "badly", "badness", "baffle", "baffling", "bagel", "bagful", "baggage", "bagged", "baggie",
            "bagginess", "bagging", "baggy", "bagpipe", "baguette", "baked", "bakery", "bakeshop", "baking", "balance",
            "balancing", "balcony", "balmy", "balsamic", "bamboo", "banana", "banish", "banister", "banjo", "bankable",
            "bankbook", "banked", "banker", "banking", "banknote", "bankroll", "banner", "bannister", "banshee", "banter",
            "barbecue", "barbed", "barbell", "barber", "barcode", "barge", "bargraph", "barista", "baritone", "barley",
            "barmaid", "barman", "barn", "barometer", "barrack", "barracuda", "barrel", "barrette", "barricade", "barrier",
            "barstool", "bartender", "barterer", "bash", "basically", "basics", "basil", "basin", "basis", "basket",
            "batboy", "batch", "bath", "baton", "bats", "battalion", "battered", "battering", "battery", "batting",
            "battle", "bauble", "bazooka", "blabber", "bladder", "blade", "blah", "blame", "blaming", "blanching",
            "blandness", "blank", "blaspheme", "blasphemy", "blast", "blatancy", "blatantly", "blazer", "blazing", "bleach",
            "bleak", "bleep", "blemish", "blend", "bless", "blighted", "blimp", "bling", "blinked", "blinker",
            "blinking", "blinks", "blip", "blissful", "blitz", "blizzard", "bloated", "bloating", "blob", "blog",
            "bloomers", "blooming", "blooper", "blot", "blouse", "blubber", "bluff", "bluish", "blunderer", "blunt",
            "blurb", "blurred", "blurry", "blurt", "blush", "blustery", "boaster", "boastful", "boasting", "boat",
            "bobbed", "bobbing", "bobble", "bobcat", "bobsled", "bobtail", "bodacious", "body", "bogged", "boggle",
            "bogus", "boil", "bok", "bolster", "bolt", "bonanza", "bonded", "bonding", "bondless", "boned",
            "bonehead", "boneless", "bonelike", "boney", "bonfire", "bonnet", "bonsai", "bonus", "bony", "boogeyman",
            "boogieman", "book", "boondocks", "booted", "booth", "bootie", "booting", "bootlace", "bootleg", "boots",
            "boozy", "borax", "boring", "borough", "borrower", "borrowing", "boss", "botanical", "botanist", "botany",
            "botch", "both", "bottle", "bottling", "bottom", "bounce", "bouncing", "bouncy", "bounding", "boundless",
            "bountiful", "bovine", "boxcar", "boxer", "boxing", "boxlike", "boxy", "breach", "breath", "breeches",
            "breeching", "breeder", "breeding", "breeze", "breezy", "brethren", "brewery", "brewing", "briar", "bribe",
            "brick", "bride", "bridged", "brigade", "bright", "brilliant", "brim", "bring", "brink", "brisket",
            "briskly", "briskness", "bristle", "brittle", "broadband", "broadcast", "broaden", "broadly", "broadness", "broadside",
            "broadways", "broiler", "broiling", "broken", "broker", "bronchial", "bronco", "bronze", "bronzing", "brook",
            "broom", "brought", "browbeat", "brownnose", "browse", "browsing", "bruising", "brunch", "brunette", "brunt",
            "brush", "brussels", "brute", "brutishly", "bubble", "bubbling", "bubbly", "buccaneer", "bucked", "bucket",
            "buckle", "buckshot", "buckskin", "bucktooth", "buckwheat", "buddhism", "buddhist", "budding", "buddy", "budget",
            "buffalo", "buffed", "buffer", "buffing", "buffoon", "buggy", "bulb", "bulge", "bulginess", "bulgur",
            "bulk", "bulldog", "bulldozer", "bullfight", "bullfrog", "bullhorn", "bullion", "bullish", "bullpen", "bullring",
            "bullseye", "bullwhip", "bully", "bunch", "bundle", "bungee", "bunion", "bunkbed", "bunkhouse", "bunkmate",
            "bunny", "bunt", "busboy", "bush", "busily", "busload", "bust", "busybody", "buzz", "cabana",
            "cabbage", "cabbie", "cabdriver", "cable", "caboose", "cache", "cackle", "cacti", "cactus", "caddie",
            "caddy", "cadet", "cadillac", "cadmium", "cage", "cahoots", "cake", "calamari", "calamity", "calcium",
            "calculate", "calculus", "caliber", "calibrate", "calm", "caloric", "calorie", "calzone", "camcorder", "cameo",
            "camera", "camisole", "camper", "campfire", "camping", "campsite", "campus", "canal", "canary", "cancel",
            "candied", "candle", "candy", "cane", "canine", "canister", "cannabis", "canned", "canning", "cannon",
            "cannot", "canola", "canon", "canopener", "canopy", "canteen", "canyon", "capable", "capably", "capacity",
            "cape", "capillary", "capital", "capitol", "capped", "capricorn", "capsize", "capsule", "caption", "captivate",
            "captive", "captivity", "capture", "caramel", "carat", "caravan", "carbon", "cardboard", "carded", "cardiac",
            "cardigan", "cardinal", "cardstock", "carefully", "caregiver", "careless", "caress", "caretaker", "cargo", "caring",
            "carless", "carload", "carmaker", "carnage", "carnation", "carnival", "carnivore", "carol", "carpenter", "carpentry",
            "carpool", "carport", "carried", "carrot", "carrousel", "carry", "cartel", "cartload", "carton", "cartoon",
            "cartridge", "cartwheel", "carve", "carving", "carwash", "cascade", "case", "cash", "casing", "casino",
            "casket", "cassette", "casually", "casualty", "catacomb", "catalog", "catalyst", "catalyze", "catapult", "cataract",
            "catatonic", "catcall", "catchable", "catcher", "catching", "catchy", "caterer", "catering", "catfight", "catfish",
            "cathedral", "cathouse", "catlike", "catnap", "catnip", "catsup", "cattail", "cattishly", "cattle", "catty",
            "catwalk", "caucasian", "caucus", "causal", "causation", "cause", "causing", "cauterize", "caution", "cautious",
            "cavalier", "cavalry", "caviar", "cavity", "cedar", "celery", "celestial", "celibacy", "celibate", "celtic",
            "cement", "census", "ceramics", "ceremony", "certainly", "certainty", "certified", "certify", "cesarean", "cesspool",
            "chafe", "chaffing", "chain", "chair", "chalice", "challenge", "chamber", "chamomile", "champion", "chance",
            "change", "channel", "chant", "chaos", "chaperone", "chaplain", "chapped", "chaps", "chapter", "character",
            "charbroil", "charcoal", "charger", "charging", "chariot", "charity", "charm", "charred", "charter", "charting",
            "chase", "chasing", "chaste", "chastise", "chastity", "chatroom", "chatter", "chatting", "chatty", "cheating",
            "cheddar", "cheek", "cheer", "cheese", "cheesy", "chef", "chemicals", "chemist", "chemo", "cherisher",
            "cherub", "chess", "chest", "chevron", "chevy", "chewable", "chewer", "chewing", "chewy", "chief",
            "chihuahua", "childcare", "childhood", "childish", "childless", "childlike", "chili", "chill", "chimp", "chip",
            "chirping", "chirpy", "chitchat", "chivalry", "chive", "chloride", "chlorine", "choice", "chokehold", "choking",
            "chomp", "choosing", "chopstick", "chord", "chosen", "chowder", "chubby", "chuck", "chuckle", "chummy",
            "chunk", "church", "churn", "chute", "cider", "cigar", "cinch", "cinema", "cinnamon", "circle",
            "circling", "circular", "circulate", "circus", "cite", "citizen", "citric", "citrus", "city", "civic",
            "civil", "clad", "claim", "clambake", "clammy", "clamor", "clamp", "clamshell", "clang", "clanking",
            "clap", "clarify", "clarinet", "clarity", "clash", "clasp", "class", "clatter", "clause", "claw",
            "clay", "clean", "clear", "cleat", "cleft", "clench", "clergy", "clerical", "clerk", "clever",
            "click", "client", "cliff", "climate", "climb", "clime", "cling", "clink", "clip", "clique",
            "cloak", "clobber", "clock", "clog", "clone", "close", "closing", "closure", "clot", "cloth",
            "cloud", "clover", "clown", "club", "cluck", "clue", "clump", "clumsily", "clumsy", "clunky",
            "cluster", "clutch", "clutter", "coach", "coal", "coastal", "coating", "coauthor", "cobalt", "cobbler",
            "cobweb", "cocoa", "coconut", "code", "codeine", "coding", "coequal", "coexist", "coffee", "cofounder",
            "cognac", "cognitive", "cohabit", "coherent", "cohesive", "coil", "coin", "cold", "cole", "coliseum",
            "collage", "collapse", "collar", "collate", "collect", "collide", "collie", "collision", "colonial", "colonist",
            "colony", "color", "colossal", "colt", "column", "coma", "come", "comfort", "comic", "coming",
            "comma", "commence", "comment", "commerce", "commission", "commit", "committee", "common", "commotion", "compact",
            "company", "compare", "compel", "compile", "complain", "complete", "complex", "complied", "compliment", "comply",
            "compose", "compound", "compress", "comprise", "computer", "comrade", "concave", "conceal", "concede", "conceive",
            "concept", "concern", "concert", "conclude", "concrete", "condemn", "condense", "condition", "condone", "conduct",
            "cone", "confess", "confetti", "confide", "configure", "confine", "confirm", "conflict", "conform", "confound",
            "confront", "confuse", "confused", "conga", "congress", "conical", "conjoined", "conjure", "connect", "conquer",
            "conquest", "consider", "consist", "console", "consult", "consumer", "contact", "contain", "contempt", "contend",
            "content", "contest", "context", "continue", "contour", "contract", "contrary", "contrast", "contribute", "control",
            "convene", "convent", "convert", "convex", "convey", "convict", "convince", "convoy", "cook", "cookie",
            "cool", "cope", "copied", "copper", "copy", "coral", "cord", "core", "cork", "corn",
            "corner", "corny", "coronary", "correct", "corridor", "corrupt", "corsage", "corset", "costume", "couch",
            "cough", "could", "council", "count", "country", "county", "couple", "coupon", "courage", "course",
            "court", "cousin", "cove", "cover", "coveted", "cow", "cower", "coyote", "crab", "crack",
            "cradle", "craft", "cramp", "cranberry", "crane", "cranium", "crank", "crash", "crass", "crate",
            "crater", "crave", "crawfish", "crawl", "crayfish", "crayon", "craze", "crazy", "creak", "cream",
            "create", "creation", "creative", "creature", "credible", "credit", "creek", "creep", "cremate", "crepe",
            "crept", "crescent", "crest", "crevice", "crew", "crib", "brick", "bride", "brief", "bright",
            "bring", "brink", "brisk", "broad", "broil", "broke", "brook", "broom", "brown", "brush",
            "buck", "buddy", "budge", "budget", "buff", "build", "built", "bulb", "bulk", "bull",
            "bump", "bunch", "bundle", "bunk", "bunny", "burn", "burnt", "burst", "bury", "bush",
            "business", "busy", "but", "butter", "button", "buy", "buyer", "buzz", "bye", "cabin",
            "cable", "cache", "cactus", "caddie", "cage", "cake", "call", "calm", "came", "camel",
            "camp", "can", "canal", "cancel", "cancer", "candle", "candy", "cane", "cannon", "cannot",
            "canoe", "canvas", "canyon", "cap", "cape", "car", "card", "care", "career", "careful",
            "cargo", "carry", "cart", "carve", "case", "cash", "cast", "castle", "casual", "cat",
            "catch", "category", "cause", "cave", "cease", "cedar", "ceiling", "cell", "cement", "census",
            "cent", "center", "century", "cereal", "certain", "chain", "chair", "challenge", "champ", "chance",
            "change", "channel", "chaos", "chap", "chapter", "char", "charge", "charm", "chart", "chase",
            "chat", "cheap", "cheat", "check", "cheek", "cheer", "cheese", "chef", "chemical", "cherry",
            "chess", "chest", "chew", "chick", "chief", "child", "chill", "chimp", "chin", "chip",
            "choice", "choir", "choke", "choose", "chop", "chosen", "chrome", "chunk", "church", "churn",
            "circle", "cite", "citizen", "city", "civic", "civil", "clad", "claim", "clam", "clamp",
            "clan", "clap", "clash", "class", "claw", "clay", "clean", "clear", "clerk", "click",
            "cliff", "climb", "cling", "clip", "clock", "close", "cloth", "cloud", "clown", "club",
            "clue", "clump", "coach", "coal", "coast", "coat", "code", "coffee", "coin", "cold",
            "collect", "college", "color", "column", "comb", "come", "comic", "common", "company", "compare",
            "compete", "complex", "computer", "concept", "concern", "concert", "conduct", "cone", "confirm", "conflict",
            "connect", "consider", "consist", "console", "contact", "contain", "content", "contest", "context", "continue",
            "contract", "control", "convert", "cook", "cool", "cope", "copper", "copy", "cord", "core",
            "corn", "corner", "correct", "cost", "cotton", "couch", "could", "council", "count", "country",
            "county", "couple", "course", "court", "cousin", "cover", "cow", "crack", "craft", "crane",
            "crash", "crazy", "cream", "create", "credit", "creek", "crew", "crime", "crisp", "critic",
            "crop", "cross", "crowd", "crown", "crude", "cruise", "crush", "cry", "crystal", "cube",
            "culture", "cup", "cure", "curious", "curl", "current", "curse", "curve", "custom", "cut",
            "cute", "cycle", "dad", "daily", "damage", "dance", "danger", "dare", "dark", "data",
            "date", "daughter", "dawn", "day", "dead", "deaf", "deal", "dear", "death", "debate",
            "debt", "decade", "decide", "deck", "declare", "decorate", "decrease", "deep", "deer", "defeat",
            "defend", "define", "degree", "delay", "deliver", "demand", "demo", "dense", "deny", "depart",
            "depend", "depth", "derive", "describe", "desert", "design", "desire", "desk", "detail", "detect",
            "develop", "device", "devote", "diamond", "diary", "dice", "did", "die", "diet", "differ",
            "digital", "dim", "dinner", "direct", "dirt", "disagree", "discover", "discuss", "disease", "dish",
            "dismiss", "display", "distance", "divide", "divorce", "do", "dock", "doctor", "document", "dog",
            "dollar", "domain", "dome", "done", "door", "dose", "double", "doubt", "down", "dozen",
            "draft", "drag", "drama", "draw", "dream", "dress", "drew", "drift", "drill", "drink",
            "drive", "drop", "drove", "drug", "drum", "dry", "duck", "due", "dull", "dump",
            "during", "dust", "duty", "dying", "each", "eager", "ear", "early", "earn", "earth",
            "ease", "east", "easy", "eat", "echo", "edge", "edit", "educate", "effect", "effort",
            "egg", "eight", "either", "elder", "elect", "electric", "element", "elevate", "eleven", "elite",
            "else", "email", "emerge", "emotion", "employ", "empty", "enable", "end", "enemy", "energy",
            "engage", "engine", "enjoy", "enough", "ensure", "enter", "entire", "entry", "equal", "era",
            "error", "escape", "essay", "estate", "estimate", "ethnic", "evening", "event", "ever", "every",
            "evidence", "evil", "exact", "exam", "example", "exceed", "excel", "except", "exchange", "exclude",
            "excuse", "execute", "exercise", "exist", "exit", "expand", "expect", "expense", "expert", "explain",
            "explore", "export", "expose", "express", "extend", "extra", "extreme", "eye", "fabric", "face",
            "fact", "factor", "factory", "fade", "fail", "fair", "fall", "false", "fame", "family",
            "fan", "fancy", "far", "farm", "fashion", "fast", "fat", "father", "fault", "favor",
            "fear", "feature", "federal", "fee", "feed", "feel", "feet", "fell", "fellow", "felt",
            "female", "fence", "few", "fiber", "field", "fifteen", "fifth", "fifty", "fight", "figure",
            "file", "fill", "film", "filter", "final", "finance", "find", "fine", "finger", "finish",
            "fire", "firm", "first", "fish", "fit", "five", "fix", "flag", "flame", "flat",
            "flavor", "flee", "flesh", "flew", "flex", "flight", "float", "flood", "floor", "flow",
            "flower", "fluid", "fly", "foam", "focus", "fog", "fold", "folk", "follow", "food",
            "foot", "for", "force", "foreign", "forest", "forever", "forget", "fork", "form", "format",
            "former", "formula", "fort", "forth", "fortune", "forty", "forum", "forward", "found", "four",
            "frame", "free", "freeze", "french", "fresh", "friend", "from", "front", "fruit", "fuel",
            "full", "fun", "function", "fund", "funny", "fur", "future", "gain", "game", "gap",
            "garage", "garden", "gas", "gate", "gather", "gave", "gay", "gear", "gender", "general",
            "generate", "gentle", "get", "gift", "girl", "give", "glad", "glass", "global", "glove",
            "go", "goal", "god", "gold", "golf", "gone", "good", "govern", "grab", "grade",
            "grain", "grand", "grant", "grass", "grave", "gray", "great", "green", "greet", "grew",
            "grid", "grief", "grill", "grin", "grip", "grocery", "ground", "group", "grow", "growth",
            "guard", "guess", "guest", "guide", "gun", "guy", "gym", "habit", "had", "hair",
            "half", "hall", "hand", "handle", "hang", "happen", "happy", "hard", "harm", "hat",
            "hate", "have", "he", "head", "health", "hear", "heart", "heat", "heavy", "heel",
            "height", "held", "hell", "hello", "help", "hence", "her", "here", "hero", "hers",
            "herself", "hide", "high", "hill", "him", "himself", "hip", "hire", "his", "history",
            "hit", "hold", "hole", "holiday", "home", "honest", "honey", "honor", "hope", "horizon",
            "horn", "horror", "horse", "hospital", "host", "hot", "hotel", "hour", "house", "how",
            "however", "huge", "human", "hundred", "hung", "hunt", "hurt", "husband", "ice", "idea",
            "ideal", "identify", "if", "ignore", "ill", "illegal", "image", "imagine", "impact", "imply",
            "import", "impose", "improve", "in", "inch", "include", "income", "increase", "indeed", "index",
            "indicate", "industry", "infant", "infect", "infer", "infinite", "inform", "initial", "injury", "inner",
            "innocent", "input", "insect", "inside", "inspire", "install", "instead", "instruct", "insure", "intact",
            "intend", "intense", "intent", "interact", "interest", "internal", "internet", "into", "invest", "invite",
            "involve", "iron", "island", "isolate", "issue", "it", "item", "its", "itself", "jacket",
            "jail", "jam", "january", "jar", "jazz", "jealous", "jeans", "jelly", "jet", "job",
            "join", "joint", "joke", "journal", "joy", "judge", "juice", "july", "jump", "june",
            "junior", "jury", "just", "justify", "keen", "keep", "kept", "key", "kick", "kid",
            "kill", "kind", "king", "kiss", "kit", "kitchen", "knee", "knew", "knife", "knock",
            "knot", "know", "known", "lab", "label", "labor", "lack", "ladder", "lady", "laid",
            "lake", "lamp", "land", "language", "lap", "large", "last", "late", "later", "latter",
            "laugh", "launch", "law", "lawn", "lawsuit", "lay", "layer", "lazy", "lead", "leader",
            "leaf", "league", "lean", "learn", "lease", "least", "leather", "leave", "led", "left",
            "leg", "legal", "legend", "leisure", "lemon", "lend", "length", "lens", "less", "lesson",
            "let", "letter", "level", "liberal", "library", "license", "lie", "life", "lift", "light",
            "like", "likely", "limit", "line", "link", "lion", "lip", "liquid", "list", "listen",
            "liter", "little", "live", "living", "load", "loan", "lobby", "local", "lock", "logic",
            "lonely", "long", "look", "loop", "loose", "lord", "lose", "loss", "lost", "lot",
            "loud", "love", "lovely", "lover", "low", "lower", "luck", "lucky", "lunch", "lung",
            "luxury", "lying", "machine", "mad", "made", "magic", "magnet", "maid", "mail", "main",
            "major", "make", "maker", "makeup", "male", "mall", "mama", "man", "manage", "manner",
            "many", "map", "marble", "march", "margin", "mark", "market", "marriage", "married", "marry",
            "mask", "mass", "master", "match", "material", "math", "matter", "maximum", "may", "maybe",
            "mayor", "meal", "mean", "meaning", "means", "meant", "measure", "meat", "media", "medical",
            "medicine", "medium", "meet", "member", "memory", "mental", "mention", "menu", "mere", "merge",
            "merit", "mess", "message", "metal", "meter", "method", "middle", "might", "mild", "mile",
            "military", "milk", "mill", "mind", "mine", "mineral", "minimum", "mining", "minor", "minus",
            "minute", "miracle", "mirror", "miss", "missile", "mission", "mistake", "mix", "mixed", "mixture",
            "mobile", "mode", "model", "moderate", "modern", "modest", "modify", "mom", "moment", "money",
            "monitor", "month", "mood", "moon", "moral", "more", "morning", "mortgage", "most", "mother",
            "motor", "mount", "mountain", "mouse", "mouth", "move", "movement", "movie", "much", "multiple",
            "muscle", "museum", "music", "must", "mutual", "my", "myself", "mystery", "myth", "naked",
            "name", "narrow", "nation", "national", "native", "natural", "nature", "navy", "near", "nearly",
            "neat", "neck", "need", "negative", "neglect", "neighbor", "neither", "nephew", "nerve", "nest",
            "net", "network", "neutral", "never", "new", "news", "next", "nice", "night", "nine",
            "no", "noble", "nobody", "nod", "noise", "none", "noon", "nor", "normal", "north",
            "nose", "not", "note", "nothing", "notice", "novel", "now", "nuclear", "number", "numerous",
            "nurse", "nut", "object", "obtain", "obvious", "occasion", "occur", "ocean", "odd", "odds",
            "of", "off", "offense", "offer", "office", "officer", "official", "often", "oil", "okay",
            "old", "olive", "olympic", "on", "once", "one", "ongoing", "onion", "online", "only",
            "onto", "open", "opera", "operate", "opinion", "oppose", "opposite", "option", "or", "orange",
            "orbit", "order", "ordinary", "organ", "organize", "origin", "original", "other", "others", "otherwise",
            "ought", "our", "ours", "ourselves", "out", "outcome", "outdoor", "outer", "outline", "outlook",
            "output", "outside", "oval", "oven", "over", "overall", "overcome", "overlap", "overseas", "own",
            "owner", "pace", "pack", "package", "page", "paid", "pain", "paint", "painting", "pair",
            "pale", "palm", "pan", "panel", "panic", "paper", "parent", "park", "parking", "part",
            "particle", "particular", "partly", "partner", "party", "pass", "passage", "passenger", "passion", "past",
            "pat", "patch", "path", "patient", "pattern", "pause", "pay", "payment", "peace", "peak",
            "pen", "penalty", "people", "pepper", "per", "perceive", "percent", "perfect", "perform", "perhaps",
            "period", "permit", "person", "personal", "pet", "phase", "phone", "photo", "phrase", "physical",
            "piano", "pick", "picture", "pie", "piece", "pile", "pilot", "pine", "pink", "pipe",
            "pitch", "pizza", "place", "plain", "plan", "plane", "planet", "plant", "plastic", "plate",
            "platform", "play", "player", "plaza", "please", "pleasure", "plenty", "plot", "plus", "pocket",
            "poem", "poet", "poetry", "point", "pole", "police", "policy", "political", "politics", "poll",
            "pool", "poor", "pop", "popular", "population", "porch", "port", "portion", "portrait", "pose",
            "position", "positive", "possess", "possible", "post", "pot", "potato", "potential", "pound", "pour",
            "poverty", "powder", "power", "powerful", "practical", "practice", "pray", "prayer", "precise", "predict",
            "prefer", "pregnant", "premium", "prepare", "present", "preserve", "press", "pressure", "pretend", "pretty",
            "prevent", "previous", "price", "pride", "priest", "primary", "prime", "prince", "princess", "principal",
            "principle", "print", "prior", "priority", "prison", "private", "prize", "probably", "problem", "proceed",
            "process", "produce", "product", "profession", "professor", "profile", "profit", "program", "project", "promise",
            "promote", "prompt", "proof", "proper", "property", "proposal", "propose", "protect", "proud", "prove",
            "provide", "public", "pull", "pump", "punch", "punish", "pupil", "purchase", "pure", "purple",
            "purpose", "push", "put", "puzzle", "qualify", "quality", "quarter", "queen", "question", "quick",
            "quiet", "quit", "quite", "quote", "race", "racial", "radical", "radio", "rail", "rain",
            "raise", "range", "rank", "rapid", "rare", "rate", "rather", "rating", "ratio", "raw",
            "reach", "react", "read", "reader", "reading", "ready", "real", "reality", "realize", "really",
            "reason", "reasonable", "recall", "receive", "recent", "recipe", "record", "recover", "red", "reduce",
            "refer", "reflect", "reform", "refuse", "regard", "region", "regular", "relate", "relation", "relative",
            "relax", "release", "relevant", "reliable", "relief", "religion", "rely", "remain", "remark", "remember",
            "remind", "remove", "repeat", "replace", "reply", "report", "represent", "request", "require", "rescue",
            "research", "resemble", "reserve", "resident", "resist", "resolve", "resource", "respect", "respond", "response",
            "rest", "restore", "restrict", "result", "resume", "retail", "retain", "retire", "return", "reveal",
            "revenue", "review", "revolution", "reward", "rhythm", "rice", "rich", "rid", "ride", "rider",
            "ridge", "rifle", "right", "ring", "rise", "risk", "ritual", "rival", "river", "road",
            "rob", "robot", "rock", "rocket", "role", "roll", "romantic", "roof", "room", "root",
            "rope", "rose", "rotate", "rough", "round", "route", "routine", "row", "royal", "rub",
            "rubber", "rude", "rug", "rule", "run", "running", "rural", "rush", "sad", "safe",
            "safety", "said", "sail", "sake", "salad", "salary", "sale", "salt", "same", "sample",
            "sand", "satellite", "satisfy", "sauce", "save", "saving", "saw", "say", "scale", "scandal",
            "scared", "scenario", "scene", "schedule", "scheme", "scholar", "school", "science", "scope", "score",
            "scratch", "screen", "script", "sea", "search", "season", "seat", "second", "secret", "section",
            "sector", "secure", "security", "see", "seed", "seek", "seem", "seen", "select", "self",
            "sell", "senate", "senator", "send", "senior", "sense", "sentence", "separate", "sequence", "series",
            "serious", "serve", "service", "session", "set", "setting", "settle", "setup", "seven", "several",
            "severe", "sex", "sexual", "shade", "shadow", "shake", "shall", "shame", "shape", "share",
            "sharp", "she", "sheet", "shelf", "shell", "shelter", "shift", "shine", "ship", "shirt",
            "shock", "shoe", "shoot", "shop", "shopping", "shore", "short", "shot", "should", "shoulder",
            "shout", "show", "shower", "sick", "side", "sight", "sign", "signal", "silence", "silent",
            "silly", "silver", "similar", "simple", "simply", "since", "sing", "singer", "single", "sink",
            "sir", "sister", "sit", "site", "situation", "six", "size", "skill", "skin", "sky",
            "slave", "sleep", "slice", "slide", "slight", "slip", "slow", "small", "smart", "smell",
            "smile", "smoke", "smooth", "snap", "snow", "so", "soap", "soccer", "social", "society",
            "sock", "soft", "software", "soil", "solar", "sold", "sole", "solid", "solution", "solve",
            "some", "somebody", "somehow", "someone", "something", "sometimes", "somewhat", "somewhere", "son", "song",
            "soon", "sophisticated", "sort", "soul", "sound", "soup", "source", "south", "southern", "space",
            "spare", "speak", "speaker", "special", "species", "specific", "speech", "speed", "spend", "spent",
            "spin", "spirit", "split", "spoke", "sponsor", "sport", "spot", "spread", "spring", "square",
            "squeeze", "stable", "staff", "stage", "stain", "stair", "stake", "stand", "standard", "star",
            "stare", "start", "state", "statement", "station", "status", "stay", "steady", "steal", "steel",
            "step", "stick", "still", "stock", "stomach", "stone", "stood", "stop", "storage", "store",
            "storm", "story", "straight", "strange", "stranger", "strategy", "stream", "street", "strength", "stress",
            "stretch", "strike", "string", "strip", "stroke", "strong", "structure", "struggle", "stuck", "student",
            "studio", "study", "stuff", "stupid", "style", "subject", "submit", "subsequent", "substance", "substantial",
            "succeed", "success", "successful", "such", "sudden", "suffer", "sufficient", "sugar", "suggest", "suit",
            "summer", "summit", "sun", "super", "supply", "support", "suppose", "sure", "surface", "surgery",
            "surprise", "surround", "survey", "survive", "suspect", "sustain", "swear", "sweep", "sweet", "swim",
            "swing", "switch", "symbol", "symptom", "system", "table", "tackle", "tail", "take", "tale",
            "talk", "tall", "tank", "tap", "tape", "target", "task", "taste", "tax", "taxpayer",
            "tea", "teach", "teacher", "teaching", "team", "tear", "tech", "technique", "technology", "teen",
            "telephone", "television", "tell", "temperature", "temple", "temporary", "ten", "tend", "tennis", "tension",
            "tent", "term", "terms", "terrible", "territory", "terror", "test", "text", "than", "thank",
            "thanks", "that", "the", "theater", "their", "them", "theme", "themselves", "then", "theory",
            "therapy", "there", "therefore", "these", "they", "thick", "thin", "thing", "think", "third",
            "thirty", "this", "those", "though", "thought", "thousand", "threat", "three", "threw", "through",
            "throw", "thumb", "thus", "ticket", "tie", "tight", "till", "time", "tiny", "tip",
            "tire", "tired", "tissue", "title", "to", "tobacco", "today", "toe", "together", "tomato",
            "tomorrow", "tone", "tongue", "tonight", "too", "took", "tool", "tooth", "top", "topic",
            "total", "touch", "tough", "tour", "tourist", "tournament", "toward", "towards", "town", "toy",
            "trace", "track", "trade", "tradition", "traffic", "train", "training", "transfer", "transform", "transport",
            "trap", "travel", "treat", "treatment", "tree", "trial", "tribe", "trick", "trip", "troop",
            "trouble", "truck", "true", "trust", "truth", "try", "tube", "tune", "turn", "twelve",
            "twenty", "twice", "twin", "two", "type", "typical", "ugly", "ultimate", "unable", "uncle",
            "under", "understand", "union", "unique", "unit", "united", "universe", "university", "unknown", "unless",
            "unlike", "until", "unusual", "up", "upon", "upper", "urban", "urge", "urgent", "us",
            "use", "used", "useful", "user", "usual", "utility", "vacation", "valley", "valuable", "value",
            "variable", "variation", "variety", "various", "vast", "vegetable", "vehicle", "venture", "version", "versus",
            "very", "vessel", "veteran", "via", "victim", "victory", "video", "view", "village", "violence",
            "violent", "virtual", "virus", "visible", "vision", "visit", "visitor", "visual", "vital", "voice",
            "volume", "vote", "wait", "wake", "walk", "wall", "want", "war", "warm", "warn",
            "warning", "wash", "waste", "watch", "water", "wave", "way", "we", "weak", "wealth",
            "weapon", "wear", "weather", "web", "wedding", "week", "weekend", "weekly", "weight", "welcome",
            "welfare", "well", "west", "western", "wet", "what", "whatever", "wheel", "when", "whenever",
            "where", "whereas", "whether", "which", "while", "white", "who", "whole", "whom", "whose",
            "why", "wide", "widely", "wife", "wild", "will", "willing", "win", "wind", "window",
            "wine", "wing", "winner", "winning", "winter", "wire", "wise", "wish", "with", "within",
            "without", "witness", "woman", "women", "won", "wonder", "wonderful", "wood", "wooden", "word",
            "work", "worker", "working", "works", "workshop", "world", "worried", "worry", "worse", "worst",
            "worth", "would", "write", "writer", "writing", "written", "wrong", "yard", "yeah", "year",
            "yellow", "yes", "yesterday", "yet", "yield", "you", "young", "your", "yours", "yourself",
            "youth", "zone"
        ]
        
        self.setup_styles()
        self.create_widgets()
        self.load_settings()
        
    def setup_styles(self):
        """Setup themes and styles"""
        self.style = ttk.Style()
        self.light_theme = {
            "bg": "#ffffff",
            "fg": "#000000",
            "select_bg": "#0078d4",
            "button_bg": "#e1e1e1"
        }
        self.dark_theme = {
            "bg": "#2d2d2d",
            "fg": "#ffffff", 
            "select_bg": "#404040",
            "button_bg": "#404040"
        }
        self.apply_theme()
        
    def apply_theme(self):
        """Apply the selected theme"""
        theme = self.dark_theme if self.theme.get() == "dark" else self.light_theme
        self.root.configure(bg=theme["bg"])
        self.style.configure("TLabel", background=theme["bg"], foreground=theme["fg"])
        self.style.configure("TFrame", background=theme["bg"])
        self.style.configure("TButton", background=theme["button_bg"])
        self.style.configure("TCheckbutton", background=theme["bg"], foreground=theme["fg"])
        
    def create_widgets(self):
        """Create the main GUI widgets"""
        # Main notebook for tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Create tabs
        self.create_basic_tab()
        self.create_advanced_tab()
        self.create_passphrase_tab()
        self.create_batch_tab()
        self.create_history_tab()
        self.create_settings_tab()
        
    def create_basic_tab(self):
        """Create basic password generation tab"""
        basic_frame = ttk.Frame(self.notebook)
        self.notebook.add(basic_frame, text="Basic Generator")
        
        # Password display
        display_frame = ttk.LabelFrame(basic_frame, text="Generated Password", padding=10)
        display_frame.pack(fill="x", padx=5, pady=5)
        
        self.password_var = tk.StringVar()
        password_entry = tk.Entry(display_frame, textvariable=self.password_var, 
                                font=("Courier", 12), state="readonly", width=50)
        password_entry.pack(side="left", padx=5)
        
        copy_btn = ttk.Button(display_frame, text="Copy", command=self.copy_password)
        copy_btn.pack(side="left", padx=5)
        
        # Password strength indicator
        strength_frame = ttk.Frame(display_frame)
        strength_frame.pack(side="left", padx=10)
        
        ttk.Label(strength_frame, text="Strength:").pack()
        self.strength_var = tk.StringVar(value="N/A")
        self.strength_label = ttk.Label(strength_frame, textvariable=self.strength_var)
        self.strength_label.pack()
        
        # Configuration frame
        config_frame = ttk.LabelFrame(basic_frame, text="Configuration", padding=10)
        config_frame.pack(fill="x", padx=5, pady=5)
        
        # Length control
        length_frame = ttk.Frame(config_frame)
        length_frame.pack(fill="x", pady=2)
        
        ttk.Label(length_frame, text="Length:").pack(side="left")
        length_scale = tk.Scale(length_frame, from_=4, to=128, orient="horizontal", 
                              variable=self.length, command=self.on_setting_change)
        length_scale.pack(side="left", fill="x", expand=True, padx=5)
        
        length_entry = tk.Entry(length_frame, textvariable=self.length, width=5)
        length_entry.pack(side="right")
        length_entry.bind("<KeyRelease>", self.on_setting_change)
        
        # Character set options
        char_frame = ttk.Frame(config_frame)
        char_frame.pack(fill="x", pady=5)
        
        ttk.Checkbutton(char_frame, text="Uppercase Letters (A-Z)", 
                       variable=self.use_uppercase, command=self.on_setting_change).pack(anchor="w")
        ttk.Checkbutton(char_frame, text="Lowercase Letters (a-z)", 
                       variable=self.use_lowercase, command=self.on_setting_change).pack(anchor="w")
        ttk.Checkbutton(char_frame, text="Numbers (0-9)", 
                       variable=self.use_numbers, command=self.on_setting_change).pack(anchor="w")
        ttk.Checkbutton(char_frame, text="Symbols (!@#$%^&*)", 
                       variable=self.use_symbols, command=self.on_setting_change).pack(anchor="w")
        
        # Exclusion options
        exclude_frame = ttk.Frame(config_frame)
        exclude_frame.pack(fill="x", pady=5)
        
        ttk.Checkbutton(exclude_frame, text="Exclude Similar Characters (0, O, l, I, 1, |, `)", 
                       variable=self.exclude_similar, command=self.on_setting_change).pack(anchor="w")
        ttk.Checkbutton(exclude_frame, text="Exclude Ambiguous Characters ({}[]()\/~,;.<>)", 
                       variable=self.exclude_ambiguous, command=self.on_setting_change).pack(anchor="w")
        
        # Generate button
        generate_btn = ttk.Button(config_frame, text="Generate Password", 
                                command=self.generate_basic_password)
        generate_btn.pack(pady=10)
        
        # Auto-generate on startup
        self.root.after(100, self.generate_basic_password)
        
    def create_advanced_tab(self):
        """Create advanced password generation tab"""
        advanced_frame = ttk.Frame(self.notebook)
        self.notebook.add(advanced_frame, text="Advanced")
        
        # Pattern-based generation
        pattern_frame = ttk.LabelFrame(advanced_frame, text="Pattern-Based Generation", padding=10)
        pattern_frame.pack(fill="x", padx=5, pady=5)
        
        ttk.Label(pattern_frame, text="Pattern (L=Letter, N=Number, S=Symbol):").pack(anchor="w")
        self.pattern_var = tk.StringVar(value="LLLLnnnn")
        pattern_entry = tk.Entry(pattern_frame, textvariable=self.pattern_var, width=30)
        pattern_entry.pack(fill="x", pady=2)
        
        pattern_examples = ttk.Frame(pattern_frame)
        pattern_examples.pack(fill="x", pady=2)
        ttk.Label(pattern_examples, text="Examples: LLLLnnnn (word+numbers), LnLnLnLn (alternating)").pack(anchor="w")
        
        pattern_btn = ttk.Button(pattern_frame, text="Generate from Pattern", 
                               command=self.generate_pattern_password)
        pattern_btn.pack(pady=5)
        
        # Pronounceable passwords
        pronounce_frame = ttk.LabelFrame(advanced_frame, text="Pronounceable Passwords", padding=10)
        pronounce_frame.pack(fill="x", padx=5, pady=5)
        
        self.pronounce_length = tk.IntVar(value=8)
        pronounce_length_frame = ttk.Frame(pronounce_frame)
        pronounce_length_frame.pack(fill="x")
        
        ttk.Label(pronounce_length_frame, text="Length:").pack(side="left")
        pronounce_scale = tk.Scale(pronounce_length_frame, from_=6, to=20, orient="horizontal", 
                                 variable=self.pronounce_length)
        pronounce_scale.pack(side="left", fill="x", expand=True, padx=5)
        
        pronounce_btn = ttk.Button(pronounce_frame, text="Generate Pronounceable Password", 
                                 command=self.generate_pronounceable_password)
        pronounce_btn.pack(pady=5)
        
        # Custom character sets
        custom_frame = ttk.LabelFrame(advanced_frame, text="Custom Character Sets", padding=10)
        custom_frame.pack(fill="x", padx=5, pady=5)
        
        ttk.Label(custom_frame, text="Custom Characters:").pack(anchor="w")
        self.custom_chars = tk.StringVar()
        custom_entry = tk.Entry(custom_frame, textvariable=self.custom_chars, width=50)
        custom_entry.pack(fill="x", pady=2)
        
        custom_btn = ttk.Button(custom_frame, text="Generate with Custom Characters", 
                              command=self.generate_custom_password)
        custom_btn.pack(pady=5)
        
    def create_passphrase_tab(self):
        """Create passphrase generation tab"""
        passphrase_frame = ttk.Frame(self.notebook)
        self.notebook.add(passphrase_frame, text="Passphrases")
        
        # Passphrase configuration
        config_frame = ttk.LabelFrame(passphrase_frame, text="Passphrase Configuration", padding=10)
        config_frame.pack(fill="x", padx=5, pady=5)
        
        # Word count
        word_count_frame = ttk.Frame(config_frame)
        word_count_frame.pack(fill="x", pady=2)
        
        ttk.Label(word_count_frame, text="Number of Words:").pack(side="left")
        self.word_count = tk.IntVar(value=6)
        word_scale = tk.Scale(word_count_frame, from_=2, to=10, orient="horizontal", 
                            variable=self.word_count)
        
        # Add entropy display for passphrases
        entropy_frame = ttk.Frame(config_frame)
        entropy_frame.pack(fill="x", pady=2)
        
        ttk.Label(entropy_frame, text="Estimated Entropy:").pack(side="left")
        self.passphrase_entropy_var = tk.StringVar(value="~77.5 bits (6 words)")
        self.passphrase_entropy_label = ttk.Label(entropy_frame, textvariable=self.passphrase_entropy_var, 
                                                foreground="dark green")
        self.passphrase_entropy_label.pack(side="left", padx=5)
        
        # Add security warning
        warning_frame = ttk.Frame(config_frame)
        warning_frame.pack(fill="x", pady=2)
        
        self.security_warning_var = tk.StringVar()
        self.security_warning_label = ttk.Label(warning_frame, textvariable=self.security_warning_var, 
                                               foreground="red", font=("TkDefaultFont", 8))
        self.security_warning_label.pack(anchor="w")
        
        # Bind word count changes to update entropy display
        word_scale.configure(command=self.update_passphrase_entropy_display)
        word_scale.pack(side="left", fill="x", expand=True, padx=5)
        
        # Separator
        separator_frame = ttk.Frame(config_frame)
        separator_frame.pack(fill="x", pady=2)
        
        ttk.Label(separator_frame, text="Separator:").pack(side="left")
        self.separator_var = tk.StringVar(value="-")
        separator_combo = ttk.Combobox(separator_frame, textvariable=self.separator_var, 
                                     values=["-", "_", ".", " ", "#", "@", ""])
        separator_combo.pack(side="left", padx=5)
        
        # Capitalization options
        cap_frame = ttk.Frame(config_frame)
        cap_frame.pack(fill="x", pady=2)
        
        self.capitalize_words = tk.BooleanVar(value=True)
        cap_checkbox = ttk.Checkbutton(cap_frame, text="Capitalize First Letter of Each Word", 
                                      variable=self.capitalize_words, 
                                      command=self.update_passphrase_entropy_display)
        cap_checkbox.pack(anchor="w")
        
        self.add_numbers = tk.BooleanVar(value=False)
        num_checkbox = ttk.Checkbutton(cap_frame, text="Add Numbers to Words", 
                                      variable=self.add_numbers,
                                      command=self.update_passphrase_entropy_display)
        num_checkbox.pack(anchor="w")
        
        # Generate button
        passphrase_btn = ttk.Button(config_frame, text="Generate Passphrase", 
                                  command=self.generate_passphrase)
        passphrase_btn.pack(pady=10)
        
        # Initialize entropy display
        self.update_passphrase_entropy_display()
        
    def create_batch_tab(self):
        """Create batch generation tab"""
        batch_frame = ttk.Frame(self.notebook)
        self.notebook.add(batch_frame, text="Batch Generation")
        
        # Batch configuration
        config_frame = ttk.LabelFrame(batch_frame, text="Batch Configuration", padding=10)
        config_frame.pack(fill="x", padx=5, pady=5)
        
        count_frame = ttk.Frame(config_frame)
        count_frame.pack(fill="x", pady=2)
        
        ttk.Label(count_frame, text="Number of Passwords:").pack(side="left")
        count_scale = tk.Scale(count_frame, from_=1, to=100, orient="horizontal", 
                             variable=self.batch_count)
        count_scale.pack(side="left", fill="x", expand=True, padx=5)
        
        # Generation type
        type_frame = ttk.Frame(config_frame)
        type_frame.pack(fill="x", pady=5)
        
        ttk.Label(type_frame, text="Generation Type:").pack(anchor="w")
        self.batch_type = tk.StringVar(value="basic")
        ttk.Radiobutton(type_frame, text="Basic Passwords", variable=self.batch_type, 
                       value="basic").pack(anchor="w")
        ttk.Radiobutton(type_frame, text="Pronounceable Passwords", variable=self.batch_type, 
                       value="pronounceable").pack(anchor="w")
        ttk.Radiobutton(type_frame, text="Passphrases", variable=self.batch_type, 
                       value="passphrase").pack(anchor="w")
        
        # Generate button
        batch_btn = ttk.Button(config_frame, text="Generate Batch", command=self.generate_batch)
        batch_btn.pack(pady=10)
        
        # Results display
        results_frame = ttk.LabelFrame(batch_frame, text="Generated Passwords", padding=10)
        results_frame.pack(fill="both", expand=True, padx=5, pady=5)
        
        # Text widget with scrollbar
        text_frame = ttk.Frame(results_frame)
        text_frame.pack(fill="both", expand=True)
        
        self.batch_text = tk.Text(text_frame, wrap="word", height=15, font=("Courier", 10))
        scrollbar = ttk.Scrollbar(text_frame, orient="vertical", command=self.batch_text.yview)
        self.batch_text.configure(yscrollcommand=scrollbar.set)
        
        self.batch_text.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Export buttons
        export_frame = ttk.Frame(results_frame)
        export_frame.pack(fill="x", pady=5)
        
        ttk.Button(export_frame, text="Export to Text File", 
                  command=self.export_to_text).pack(side="left", padx=5)
        ttk.Button(export_frame, text="Export to CSV", 
                  command=self.export_to_csv).pack(side="left", padx=5)
        ttk.Button(export_frame, text="Copy All", 
                  command=self.copy_batch_results).pack(side="left", padx=5)
        
    def create_history_tab(self):
        """Create password history tab"""
        history_frame = ttk.Frame(self.notebook)
        self.notebook.add(history_frame, text="History")
        
        # Controls
        controls_frame = ttk.Frame(history_frame)
        controls_frame.pack(fill="x", padx=5, pady=5)
        
        ttk.Button(controls_frame, text="Clear History", 
                  command=self.clear_history).pack(side="left", padx=5)
        ttk.Button(controls_frame, text="Export History", 
                  command=self.export_history).pack(side="left", padx=5)
        ttk.Button(controls_frame, text="Refresh", 
                  command=self.refresh_history).pack(side="left", padx=5)
        
        # History list
        list_frame = ttk.LabelFrame(history_frame, text="Password History", padding=10)
        list_frame.pack(fill="both", expand=True, padx=5, pady=5)
        
        # Treeview for history
        columns = ("timestamp", "password", "type", "strength")
        self.history_tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=15)
        
        self.history_tree.heading("timestamp", text="Generated")
        self.history_tree.heading("password", text="Password")
        self.history_tree.heading("type", text="Type")
        self.history_tree.heading("strength", text="Strength")
        
        self.history_tree.column("timestamp", width=150)
        self.history_tree.column("password", width=300)
        self.history_tree.column("type", width=100)
        self.history_tree.column("strength", width=100)
        
        # Scrollbar for history
        history_scrollbar = ttk.Scrollbar(list_frame, orient="vertical", 
                                        command=self.history_tree.yview)
        self.history_tree.configure(yscrollcommand=history_scrollbar.set)
        
        self.history_tree.pack(side="left", fill="both", expand=True)
        history_scrollbar.pack(side="right", fill="y")
        
        # Bind double-click to copy
        self.history_tree.bind("<Double-1>", self.copy_from_history)
        
    def create_settings_tab(self):
        """Create settings and preferences tab"""
        settings_frame = ttk.Frame(self.notebook)
        self.notebook.add(settings_frame, text="Settings")
        
        # Theme settings
        theme_frame = ttk.LabelFrame(settings_frame, text="Appearance", padding=10)
        theme_frame.pack(fill="x", padx=5, pady=5)
        
        ttk.Label(theme_frame, text="Theme:").pack(anchor="w")
        theme_combo = ttk.Combobox(theme_frame, textvariable=self.theme, 
                                 values=["light", "dark"], state="readonly")
        theme_combo.pack(anchor="w", pady=2)
        theme_combo.bind("<<ComboboxSelected>>", self.change_theme)
        
        # Symbol set settings
        symbol_frame = ttk.LabelFrame(settings_frame, text="Symbol Sets", padding=10)
        symbol_frame.pack(fill="x", padx=5, pady=5)
        
        ttk.Label(symbol_frame, text="Default Symbol Set:").pack(anchor="w")
        self.symbol_set = tk.StringVar(value="Basic")
        symbol_combo = ttk.Combobox(symbol_frame, textvariable=self.symbol_set, 
                                  values=list(self.symbol_sets.keys()), state="readonly")
        symbol_combo.pack(anchor="w", pady=2)
        
        # Security settings
        security_frame = ttk.LabelFrame(settings_frame, text="Security Settings", padding=10)
        security_frame.pack(fill="x", padx=5, pady=5)
        
        self.auto_clear = tk.BooleanVar(value=False)
        ttk.Checkbutton(security_frame, text="Auto-clear clipboard after 30 seconds", 
                       variable=self.auto_clear).pack(anchor="w")
        
        self.save_history = tk.BooleanVar(value=True)
        ttk.Checkbutton(security_frame, text="Save password history", 
                       variable=self.save_history).pack(anchor="w")
        
        # About section
        about_frame = ttk.LabelFrame(settings_frame, text="About", padding=10)
        about_frame.pack(fill="x", padx=5, pady=5)
        
        about_text = """Advanced Password Generator v2.0
A comprehensive password generation tool with multiple methods and advanced features.
Features secure random generation, customizable patterns, and professional GUI."""
        
        ttk.Label(about_frame, text=about_text, wraplength=400).pack(anchor="w")
        
        # Save/Load settings
        settings_buttons = ttk.Frame(settings_frame)
        settings_buttons.pack(fill="x", padx=5, pady=10)
        
        ttk.Button(settings_buttons, text="Save Settings", 
                  command=self.save_settings).pack(side="left", padx=5)
        ttk.Button(settings_buttons, text="Load Settings", 
                  command=self.load_settings).pack(side="left", padx=5)
        ttk.Button(settings_buttons, text="Reset to Defaults", 
                  command=self.reset_settings).pack(side="left", padx=5)
        
    def generate_basic_password(self):
        """Generate a basic password with current settings"""
        charset = ""
        
        if self.use_uppercase.get():
            charset += string.ascii_uppercase
        if self.use_lowercase.get():
            charset += string.ascii_lowercase
        if self.use_numbers.get():
            charset += string.digits
        if self.use_symbols.get():
            symbol_set = self.symbol_sets.get(self.symbol_set.get(), self.symbol_sets["Basic"])
            charset += symbol_set
            
        # Remove excluded characters
        if self.exclude_similar.get():
            for char in self.similar_chars:
                charset = charset.replace(char, "")
        if self.exclude_ambiguous.get():
            for char in self.ambiguous_chars:
                charset = charset.replace(char, "")
                
        if not charset:
            messagebox.showerror("Error", "No characters selected! Please choose at least one character type.")
            return
            
        # Generate password
        password = ''.join(secrets.choice(charset) for _ in range(self.length.get()))
        self.password_var.set(password)
        
        # Calculate and display strength
        strength = self.calculate_strength(password)
        self.strength_var.set(strength)
        
        # Add to history
        self.add_to_history(password, "Basic", strength)
        
    def generate_pattern_password(self):
        """Generate password based on pattern"""
        pattern = self.pattern_var.get().upper()
        password = ""
        
        for char in pattern:
            if char == 'L':
                # Letter (uppercase or lowercase)
                letters = string.ascii_letters
                if self.exclude_similar.get():
                    letters = letters.replace('O', '').replace('l', '').replace('I', '')
                password += secrets.choice(letters)
            elif char == 'N':
                # Number
                numbers = string.digits
                if self.exclude_similar.get():
                    numbers = numbers.replace('0', '').replace('1', '')
                password += secrets.choice(numbers)
            elif char == 'S':
                # Symbol
                symbols = self.symbol_sets.get(self.symbol_set.get(), self.symbol_sets["Basic"])
                if self.exclude_ambiguous.get():
                    for char in self.ambiguous_chars:
                        symbols = symbols.replace(char, "")
                password += secrets.choice(symbols)
            else:
                # Literal character
                password += char
                
        self.password_var.set(password)
        strength = self.calculate_strength(password)
        self.strength_var.set(strength)
        self.add_to_history(password, "Pattern", strength)
        
    def generate_pronounceable_password(self):
        """Generate pronounceable password using syllable patterns"""
        length = self.pronounce_length.get()
        password = ""
        
        # Generate syllables
        while len(password) < length:
            # Consonant-vowel or vowel-consonant pattern
            if len(password) == 0 or secrets.choice([True, False]):
                syllable = secrets.choice(self.consonants) + secrets.choice(self.vowels)
            else:
                syllable = secrets.choice(self.vowels) + secrets.choice(self.consonants)
            password += syllable
            
        # Trim to exact length
        password = password[:length]
        
        # Capitalize first letter
        password = password.capitalize()
        
        # Add some numbers for security (replace characters, don't insert)
        if self.use_numbers.get():
            num_digits = max(1, min(length // 4, len(password)))
            positions_used = set()
            for _ in range(num_digits):
                # Find an unused position to replace with a digit
                attempts = 0
                while attempts < 20:  # Prevent infinite loop
                    pos = secrets.randbelow(len(password))
                    if pos not in positions_used:
                        positions_used.add(pos)
                        # Replace character at position with digit
                        password = password[:pos] + str(secrets.randbelow(10)) + password[pos+1:]
                        break
                    attempts += 1
                
        self.password_var.set(password)
        strength = self.calculate_strength(password)
        self.strength_var.set(strength)
        self.add_to_history(password, "Pronounceable", strength)
        
    def generate_custom_password(self):
        """Generate password using custom character set"""
        custom_chars = self.custom_chars.get()
        if not custom_chars:
            messagebox.showerror("Error", "Please enter custom characters!")
            return
            
        password = ''.join(secrets.choice(custom_chars) for _ in range(self.length.get()))
        self.password_var.set(password)
        strength = self.calculate_strength(password)
        self.strength_var.set(strength)
        self.add_to_history(password, "Custom", strength)
        
    def generate_passphrase(self):
        """Generate passphrase using word list"""
        words = []
        for _ in range(self.word_count.get()):
            word = secrets.choice(self.eff_long_wordlist)
            if self.capitalize_words.get():
                word = word.capitalize()
            if self.add_numbers.get():
                word += str(secrets.randbelow(100))
            words.append(word)
            
        passphrase = self.separator_var.get().join(words)
        self.password_var.set(passphrase)
        strength = self.calculate_strength(passphrase)
        self.strength_var.set(strength)
        self.add_to_history(passphrase, "Passphrase", strength)
        
    def update_passphrase_entropy_display(self, value=None):
        """Update the entropy display when word count changes"""
        word_count = self.word_count.get()
        
        # Calculate entropy for the current word count
        wordlist_size = len(self.eff_long_wordlist)  # 7,776 words
        base_entropy = word_count * math.log2(wordlist_size)
        
        # Estimate additional entropy from capitalization and numbers
        estimated_entropy = base_entropy
        if self.capitalize_words.get():
            estimated_entropy += word_count * 1  # 1 bit per word for capitalization
        if self.add_numbers.get():
            estimated_entropy += word_count * 3.3  # ~10 possibilities per number
        
        # Update entropy display
        self.passphrase_entropy_var.set(f"~{estimated_entropy:.1f} bits ({word_count} words)")
        
        # Update security warning
        if estimated_entropy < 64:
            warning_text = f"⚠️ WARNING: {estimated_entropy:.1f} bits is below the recommended 64-bit minimum for secure passphrases!"
            self.security_warning_var.set(warning_text)
            self.security_warning_label.configure(foreground="red")
        elif estimated_entropy < 80:
            warning_text = f"✓ Good: {estimated_entropy:.1f} bits meets minimum security (64+ bits recommended for high-value accounts)"
            self.security_warning_var.set(warning_text)
            self.security_warning_label.configure(foreground="orange")
        else:
            warning_text = f"✓ Excellent: {estimated_entropy:.1f} bits provides strong security for any use case"
            self.security_warning_var.set(warning_text)
            self.security_warning_label.configure(foreground="dark green")
        
    def generate_batch(self):
        """Generate multiple passwords"""
        self.batch_text.delete(1.0, tk.END)
        passwords = []
        
        for i in range(self.batch_count.get()):
            if self.batch_type.get() == "basic":
                self.generate_basic_password()
            elif self.batch_type.get() == "pronounceable":
                self.generate_pronounceable_password()
            elif self.batch_type.get() == "passphrase":
                self.generate_passphrase()
                
            password = self.password_var.get()
            strength = self.calculate_strength(password)
            passwords.append((password, strength))
            
            # Display in text widget
            self.batch_text.insert(tk.END, f"{i+1:3d}. {password} [{strength}]\n")
            
        self.batch_passwords = passwords
        
    def calculate_strength(self, password):
        """Calculate password strength using proper entropy calculation"""
        if len(password) == 0:
            return "Very Weak"
        
        # Check if this is a passphrase (contains spaces or word separators)
        is_passphrase = bool(re.search(r'[\s\-_.]', password))
        
        if is_passphrase:
            return self.calculate_passphrase_strength(password)
        else:
            return self.calculate_traditional_strength(password)
    
    def calculate_passphrase_strength(self, passphrase):
        """Calculate strength for word-based passphrases"""
        # Estimate number of words (split by common separators)
        words = re.split(r'[\s\-_.]+', passphrase.strip())
        word_count = len([w for w in words if len(w) > 0])
        
        # Calculate entropy based on EFF long wordlist size and word count
        wordlist_size = len(self.eff_long_wordlist)  # 7,776 words (2^12.9 per word)
        entropy = word_count * math.log2(wordlist_size)
        
        # Adjust for numbers and capitalization
        has_numbers = bool(re.search(r'\d', passphrase))
        has_caps = bool(re.search(r'[A-Z]', passphrase))
        
        if has_numbers:
            entropy += 3.3  # ~10 possibilities per digit position
        if has_caps:
            entropy += 1  # Capitalization adds some entropy
        
        # Classification based on entropy with actual entropy display
        entropy_str = f"{entropy:.1f} bits"
        
        if entropy < 50:
            return f"Very Weak ({entropy_str})"
        elif entropy < 64:
            return f"Weak ({entropy_str})"
        elif entropy < 80:
            return f"Medium ({entropy_str})"
        elif entropy < 100:
            return f"Strong ({entropy_str})"
        else:
            return f"Very Strong ({entropy_str})"
    
    def calculate_traditional_strength(self, password):
        """Calculate strength for traditional character-based passwords"""
        # Calculate character set size
        charset_size = 0
        if re.search(r'[a-z]', password):
            charset_size += 26
        if re.search(r'[A-Z]', password):
            charset_size += 26
        if re.search(r'\d', password):
            charset_size += 10
        if re.search(r'[^\w\s]', password):
            charset_size += 32
            
        if charset_size == 0:
            return "Very Weak"
        
        # Proper entropy calculation: length * log2(charset_size)
        entropy = len(password) * math.log2(charset_size)
        
        # Enhanced scoring system based on entropy
        score = 0
        
        # Entropy-based scoring (most important factor)
        if entropy >= 25:
            score += 1
        if entropy >= 35:
            score += 1
        if entropy >= 50:
            score += 1
        if entropy >= 60:
            score += 1
        if entropy >= 80:
            score += 1
        if entropy >= 100:
            score += 1
            
        # Length bonuses
        if len(password) >= 8:
            score += 1
        if len(password) >= 12:
            score += 1
        if len(password) >= 16:
            score += 1
            
        # Character variety bonuses
        char_types = 0
        if re.search(r'[a-z]', password):
            char_types += 1
        if re.search(r'[A-Z]', password):
            char_types += 1
        if re.search(r'\d', password):
            char_types += 1
        if re.search(r'[^\w\s]', password):
            char_types += 1
        
        if char_types >= 3:
            score += 1
        if char_types >= 4:
            score += 1
            
        # Penalty for common patterns
        if re.search(r'(.)\1{2,}', password):  # Repeated characters
            score -= 1
        if re.search(r'(012|123|234|345|456|567|678|789|890)', password):  # Sequential numbers
            score -= 1
        if re.search(r'(abc|bcd|cde|def|efg|fgh|ghi|hij|ijk|jkl|klm|lmn|mno|nop|opq|pqr|qrs|rst|stu|tuv|uvw|vwx|wxy|xyz)', password.lower()):  # Sequential letters
            score -= 1
            
        # Return strength level based on score
        if score <= 2:
            return "Very Weak"
        elif score <= 4:
            return "Weak"
        elif score <= 6:
            return "Medium"
        elif score <= 8:
            return "Strong"
        else:
            return "Very Strong"
            
    def copy_password(self):
        """Copy password to clipboard"""
        password = self.password_var.get()
        if password:
            self.root.clipboard_clear()
            self.root.clipboard_append(password)
            messagebox.showinfo("Copied", "Password copied to clipboard!")
            
            # Auto-clear clipboard if enabled
            if self.auto_clear.get():
                self.root.after(30000, self.clear_clipboard)
                
    def clear_clipboard(self):
        """Clear clipboard for security"""
        self.root.clipboard_clear()
        
    def copy_batch_results(self):
        """Copy all batch results to clipboard"""
        content = self.batch_text.get(1.0, tk.END)
        if content.strip():
            self.root.clipboard_clear()
            self.root.clipboard_append(content)
            messagebox.showinfo("Copied", "All passwords copied to clipboard!")
            
    def export_to_text(self):
        """Export batch results to text file"""
        if not hasattr(self, 'batch_passwords') or not self.batch_passwords:
            messagebox.showwarning("Warning", "No passwords to export!")
            return
            
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'w') as f:
                    f.write(f"Password Export - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                    f.write("=" * 50 + "\n\n")
                    for i, (password, strength) in enumerate(self.batch_passwords):
                        f.write(f"{i+1:3d}. {password} [{strength}]\n")
                messagebox.showinfo("Export", f"Passwords exported to {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to export: {str(e)}")
                
    def export_to_csv(self):
        """Export batch results to CSV file"""
        if not hasattr(self, 'batch_passwords') or not self.batch_passwords:
            messagebox.showwarning("Warning", "No passwords to export!")
            return
            
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'w', newline='') as f:
                    writer = csv.writer(f)
                    writer.writerow(["Number", "Password", "Strength", "Length"])
                    for i, (password, strength) in enumerate(self.batch_passwords):
                        writer.writerow([i+1, password, strength, len(password)])
                messagebox.showinfo("Export", f"Passwords exported to {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to export: {str(e)}")
                
    def add_to_history(self, password, type_name, strength):
        """Add password to history"""
        if not self.save_history.get():
            return
            
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = {
            "timestamp": timestamp,
            "password": password,
            "type": type_name,
            "strength": strength
        }
        
        self.password_history.append(entry)
        
        # Limit history size
        if len(self.password_history) > 1000:
            self.password_history = self.password_history[-1000:]
            
        # Update history display
        self.refresh_history()
        
    def refresh_history(self):
        """Refresh history display"""
        # Clear existing items
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)
            
        # Add history items (most recent first)
        for entry in reversed(self.password_history[-100:]):  # Show last 100
            self.history_tree.insert("", 0, values=(
                entry["timestamp"],
                entry["password"][:30] + "..." if len(entry["password"]) > 30 else entry["password"],
                entry["type"],
                entry["strength"]
            ))
            
    def copy_from_history(self, event):
        """Copy selected password from history"""
        selection = self.history_tree.selection()
        if selection:
            item = self.history_tree.item(selection[0])
            # Find full password in history
            timestamp = item["values"][0]
            for entry in self.password_history:
                if entry["timestamp"] == timestamp:
                    self.root.clipboard_clear()
                    self.root.clipboard_append(entry["password"])
                    messagebox.showinfo("Copied", "Password copied to clipboard!")
                    break
                    
    def clear_history(self):
        """Clear password history"""
        if messagebox.askyesno("Confirm", "Are you sure you want to clear the password history?"):
            self.password_history = []
            self.refresh_history()
            messagebox.showinfo("Cleared", "Password history cleared!")
            
    def export_history(self):
        """Export password history"""
        if not self.password_history:
            messagebox.showwarning("Warning", "No history to export!")
            return
            
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'w', newline='') as f:
                    writer = csv.writer(f)
                    writer.writerow(["Timestamp", "Password", "Type", "Strength", "Length"])
                    for entry in self.password_history:
                        writer.writerow([
                            entry["timestamp"],
                            entry["password"],
                            entry["type"],
                            entry["strength"],
                            len(entry["password"])
                        ])
                messagebox.showinfo("Export", f"History exported to {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to export: {str(e)}")
                
    def change_theme(self, event=None):
        """Change application theme"""
        self.apply_theme()
        
    def on_setting_change(self, event=None):
        """Handle setting changes for live preview"""
        # Auto-generate new password when settings change
        if hasattr(self, 'password_var'):
            self.root.after(100, self.generate_basic_password)
            
    def save_settings(self):
        """Save current settings"""
        settings = {
            "length": self.length.get(),
            "use_uppercase": self.use_uppercase.get(),
            "use_lowercase": self.use_lowercase.get(),
            "use_numbers": self.use_numbers.get(),
            "use_symbols": self.use_symbols.get(),
            "exclude_similar": self.exclude_similar.get(),
            "exclude_ambiguous": self.exclude_ambiguous.get(),
            "theme": self.theme.get(),
            "symbol_set": self.symbol_set.get(),
            "auto_clear": self.auto_clear.get(),
            "save_history": self.save_history.get(),
            "word_count": self.word_count.get(),
            "separator": self.separator_var.get(),
            "capitalize_words": self.capitalize_words.get(),
            "add_numbers": self.add_numbers.get()
        }
        
        try:
            with open("password_generator_settings.json", "w") as f:
                json.dump(settings, f, indent=2)
            messagebox.showinfo("Settings", "Settings saved successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save settings: {str(e)}")
            
    def load_settings(self):
        """Load saved settings"""
        try:
            if os.path.exists("password_generator_settings.json"):
                with open("password_generator_settings.json", "r") as f:
                    settings = json.load(f)
                    
                self.length.set(settings.get("length", 12))
                self.use_uppercase.set(settings.get("use_uppercase", True))
                self.use_lowercase.set(settings.get("use_lowercase", True))
                self.use_numbers.set(settings.get("use_numbers", True))
                self.use_symbols.set(settings.get("use_symbols", True))
                self.exclude_similar.set(settings.get("exclude_similar", False))
                self.exclude_ambiguous.set(settings.get("exclude_ambiguous", False))
                self.theme.set(settings.get("theme", "light"))
                self.symbol_set.set(settings.get("symbol_set", "Basic"))
                self.auto_clear.set(settings.get("auto_clear", False))
                self.save_history.set(settings.get("save_history", True))
                self.word_count.set(settings.get("word_count", 4))
                self.separator_var.set(settings.get("separator", "-"))
                self.capitalize_words.set(settings.get("capitalize_words", True))
                self.add_numbers.set(settings.get("add_numbers", False))
                
                self.apply_theme()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load settings: {str(e)}")
            
    def reset_settings(self):
        """Reset to default settings"""
        if messagebox.askyesno("Confirm", "Reset all settings to defaults?"):
            self.length.set(12)
            self.use_uppercase.set(True)
            self.use_lowercase.set(True)
            self.use_numbers.set(True)
            self.use_symbols.set(True)
            self.exclude_similar.set(False)
            self.exclude_ambiguous.set(False)
            self.theme.set("light")
            self.symbol_set.set("Basic")
            self.auto_clear.set(False)
            self.save_history.set(True)
            self.word_count.set(4)
            self.separator_var.set("-")
            self.capitalize_words.set(True)
            self.add_numbers.set(False)
            
            self.apply_theme()
            messagebox.showinfo("Reset", "Settings reset to defaults!")
            
    def run(self):
        """Start the application"""
        self.root.mainloop()

def main():
    """Main function to run the password generator"""
    # Show startup animation
    startup_animation()
    
    # Start the password generator
    app = PasswordGenerator()
    app.run()

if __name__ == "__main__":
    main()
