# data/crop_data.py

COMMON_CROPS = [
    "Paddy (Rice) / நெல்",
    "Sugarcane / கரும்பு",
    "Banana / வாழை",
    "Turmeric / மஞ்சள்",
    "Groundnut / வேர்க்கடலை",
    "Coconut / தென்னை",
    "Cotton / பருத்தி",
    "Maize / மக்காச்சோளம்",
    "Tomato / தக்காளி",
    "Small Onion / சின்ன வெங்காயம்",
    "Chilli / மிளகாய்",
    "Tapioca / மரவள்ளிக்கிழங்கு"
]

DISEASE_TIPS = {
    "Paddy (Rice) / நெல்": [
        {
            "name": "Blast Disease (குலை நோய்)",
            "symptoms": "Spindle-shaped spots on leaves with grey centers and brown borders.",
            "treatment": "Spray Carbendazim (250g/acre) or use Pseudomonas fluorescens (0.5kg/acre)."
        },
        {
            "name": "Brown Plant Hopper / புகையான்",
            "symptoms": "Drying of plants in circular patches (Hopper burn), yellowing at base.",
            "treatment": "Drain water from field. Spray Neem Seed Kernel Extract (NSKE 5%) or Imidacloprid."
        },
        {
            "name": "Sheath Blight (உறை அழுகல்)",
            "symptoms": "Oval or irregular greenish-grey lesions on leaf sheath near water level.",
            "treatment": "Spray Validamycin (2ml/litre) or Hexaconazole (2ml/litre)."
        },
        {
            "name": "Bacterial Leaf Blight (இலை கருகல்)",
            "symptoms": "Water-soaked yellow stripes along leaf margins that turn white and dry.",
            "treatment": "Use resistant varieties. Spray Copper Oxychloride (2.5g/litre)."
        },
        {
            "name": "Stem Borer (தண்டு துளைப்பான்)",
            "symptoms": "Dead heart in vegetative stage; white ears (empty panicles) at flowering.",
            "treatment": "Apply Chlorpyrifos granules (10kg/acre) or release Trichogramma egg parasitoids."
        }
    ],

    "Sugarcane / கரும்பு": [
        {
            "name": "Red Rot (சிவப்பு அழுகல்)",
            "symptoms": "Wilting of top leaves; red discolouration with white patches inside the stalk.",
            "treatment": "Use disease-free setts. Treat setts with Carbendazim (1g/litre) before planting."
        },
        {
            "name": "Smut (கரி நோய்)",
            "symptoms": "Long black whip-like structure emerging from the growing point of the cane.",
            "treatment": "Remove and destroy infected plants. Treat setts with hot water (52°C for 30 min)."
        },
        {
            "name": "Wilt (வாடல்)",
            "symptoms": "Yellowing of leaves, drying from tips, hollow and discoloured internodes.",
            "treatment": "Improve drainage. Use Trichoderma viride (2.5kg/acre) as soil application."
        },
        {
            "name": "Early Shoot Borer (தண்டு துளைப்பான்)",
            "symptoms": "Dead heart of central shoot with foul smell; wilting of young shoots.",
            "treatment": "Remove and destroy affected shoots. Apply Chlorpyrifos (2ml/litre) at base."
        },
        {
            "name": "Leaf Scald (இலை வெண்மை நோய்)",
            "symptoms": "White pencil-line streaks along leaf margins, leading to scalded appearance.",
            "treatment": "Use resistant varieties. Hot water treatment of setts (50°C for 2 hours)."
        }
    ],

    "Banana / வாழை": [
        {
            "name": "Sigatoka Leaf Spot (இலைப்புள்ளி நோய்)",
            "symptoms": "Yellowish-green streaks on leaves that turn brown/black with yellow halo.",
            "treatment": "Remove affected leaves. Spray Carbendazim (1g/litre) or Mancozeb (2g/litre)."
        },
        {
            "name": "Panama Wilt / Fusarium Wilt (படனாமா வாடல்)",
            "symptoms": "Yellowing of older leaves, splitting of pseudostem base, brown vascular tissue.",
            "treatment": "Remove infected plants. Apply Trichoderma viride (50g/plant) in soil."
        },
        {
            "name": "Bunchy Top (கொத்துத் தலை நோய்)",
            "symptoms": "Dark green streaks on leaf veins; new leaves are small and bunched at top.",
            "treatment": "Destroy infected plants immediately. Control aphid vectors with Dimethoate (2ml/litre)."
        },
        {
            "name": "Rhizome Rot (கிழங்கு அழுகல்)",
            "symptoms": "Water-soaked lesions on rhizome turning black, plant topples easily.",
            "treatment": "Use disease-free suckers. Drench soil with Copper Oxychloride (2.5g/litre)."
        },
        {
            "name": "Anthracnose (கனி அழுகல்)",
            "symptoms": "Dark sunken lesions on ripe fruits; premature ripening and rotting.",
            "treatment": "Spray Carbendazim (1g/litre) at bunch emergence. Store in clean, ventilated areas."
        }
    ],

    "Turmeric / மஞ்சள்": [
        {
            "name": "Rhizome Rot (கிழங்கு அழுகல்)",
            "symptoms": "Yellowing and wilting of leaves; collar region and rhizome turn brown and rot.",
            "treatment": "Treat rhizomes with Metalaxyl (2g/litre). Apply Trichoderma (2.5kg/acre) in soil."
        },
        {
            "name": "Leaf Blotch (இலைப்புள்ளி நோய்)",
            "symptoms": "Rectangular brown spots on leaf surface, often with yellow margins.",
            "treatment": "Spray Mancozeb (2g/litre) or Copper Oxychloride (2.5g/litre) at 15-day intervals."
        },
        {
            "name": "Leaf Spot (இலை கருமை நோய்)",
            "symptoms": "Small oval to round brown spots with yellowish halo on upper leaf surface.",
            "treatment": "Remove infected leaves. Spray Zineb (2g/litre) or Bordeaux mixture (1%)."
        },
        {
            "name": "Scale Insect (தராசு பூச்சி)",
            "symptoms": "Waxy white/brown scales on rhizome surface; stunted plant growth.",
            "treatment": "Treat rhizomes with Quinalphos (2ml/litre) before storage and planting."
        },
        {
            "name": "Shoot Borer (தண்டு துளைப்பான்)",
            "symptoms": "Yellowing and drying of central shoot (dead heart); boreholes in pseudostem.",
            "treatment": "Spray Quinalphos (2ml/litre) or Chlorpyrifos (2.5ml/litre) at 3-week intervals."
        }
    ],

    "Groundnut / வேர்க்கடலை": [
        {
            "name": "Tikka / Leaf Spot (திக்கா நோய்)",
            "symptoms": "Circular brown spots on leaves with yellow halos; premature defoliation.",
            "treatment": "Spray Carbendazim (1g/litre) or Mancozeb (2.5g/litre) at 15-day intervals."
        },
        {
            "name": "Stem Rot / White Mold (தண்டு அழுகல்)",
            "symptoms": "White cottony mycelial growth at stem base; plant wilts and collapses.",
            "treatment": "Apply Carbendazim (2g/kg) as seed treatment. Use Trichoderma viride in soil."
        },
        {
            "name": "Rust (துரு நோய்)",
            "symptoms": "Small orange-brown powdery pustules on undersides of leaves.",
            "treatment": "Spray Mancozeb (2g/litre) or Chlorothalonil (2g/litre) at first sign of disease."
        },
        {
            "name": "Bud Necrosis Virus (மொட்டு கருகல்)",
            "symptoms": "Necrotic spots on young leaves; growing bud turns black and dies.",
            "treatment": "Control thrips vectors with Imidacloprid (0.5ml/litre). Remove infected plants."
        },
        {
            "name": "Collar Rot (கழுத்து அழுகல்)",
            "symptoms": "Rotting at collar region of seedling; seedling collapses (damping off).",
            "treatment": "Seed treatment with Thiram (4g/kg) or Trichoderma viride (4g/kg)."
        }
    ],

    "Coconut / தென்னை": [
        {
            "name": "Root Wilt (வாடல் நோய்)",
            "symptoms": "Flaccidity (bending) of leaflets, yellowing of lower fronds, poor nut set.",
            "treatment": "Apply 50kg farmyard manure + 5kg Neem cake per tree annually. Improve drainage."
        },
        {
            "name": "Bud Rot (மொட்டு அழுகல்)",
            "symptoms": "Rotting of the central spindle/bud; foul smell; soft brown tissue at crown.",
            "treatment": "Remove rotted tissue. Apply Bordeaux paste or Copper Oxychloride in crown."
        },
        {
            "name": "Stem Bleeding (தண்டு இரத்தக்கசிவு)",
            "symptoms": "Reddish-brown liquid oozing from cracks in trunk; bark turns black.",
            "treatment": "Chisel out infected tissue. Apply Bordeaux paste (10%) on wound."
        },
        {
            "name": "Coconut Rhinoceros Beetle (காண்டாமிருக நத்தை பூச்சி)",
            "symptoms": "V-shaped cuts on fronds; holes in trunk; fronds fail to open properly.",
            "treatment": "Apply Naphthalene balls (5g/palm) in leaf axils. Use pheromone traps."
        },
        {
            "name": "Red Palm Weevil (சிவப்பு பனை வண்டு)",
            "symptoms": "Wilting and drooping of crown, oozing fermented liquid from trunk base.",
            "treatment": "Inject Monocrotophos (1ml + 5ml water) into trunk. Use pheromone traps."
        }
    ],

    "Cotton / பருத்தி": [
        {
            "name": "Bollworm (காய்ப்புழு)",
            "symptoms": "Holes in bolls and squares; damaged bolls full of frass; premature opening.",
            "treatment": "Spray Emamectin benzoate (0.5g/litre) or use Bt (Bacillus thuringiensis) spray."
        },
        {
            "name": "Leaf Curl Virus (இலை சுருட்டு நோய்)",
            "symptoms": "Upward/downward curling of leaves, thickening of veins, stunted growth.",
            "treatment": "Control whitefly vector with Imidacloprid (0.5ml/litre). Remove infected plants."
        },
        {
            "name": "Bacterial Blight (கருகல் நோய்)",
            "symptoms": "Angular water-soaked spots on leaves; dark brown lesions on stem and bolls.",
            "treatment": "Use disease-free certified seed. Spray Copper Oxychloride (2.5g/litre)."
        },
        {
            "name": "Alternaria Leaf Spot (இலைப்புள்ளி நோய்)",
            "symptoms": "Circular brown spots with concentric rings and yellow halo on leaves.",
            "treatment": "Spray Mancozeb (2g/litre) or Iprodione (1.5g/litre) at 10-day intervals."
        },
        {
            "name": "Root Rot (வேர் அழுகல்)",
            "symptoms": "Sudden wilting of plants; roots turn brown and disintegrate.",
            "treatment": "Improve drainage. Treat seeds with Trichoderma viride (4g/kg of seed)."
        }
    ],

    "Maize / மக்காச்சோளம்": [
        {
            "name": "Downy Mildew (வெண்தூள் நோய்)",
            "symptoms": "White downy growth on lower leaf surface; systemic yellowing of plants.",
            "treatment": "Seed treatment with Metalaxyl (6g/kg). Spray Mancozeb (2.5g/litre)."
        },
        {
            "name": "Leaf Blight (இலை கருகல்)",
            "symptoms": "Long elliptical tan-colored lesions with wavy margins on leaves.",
            "treatment": "Spray Mancozeb (2g/litre) or Zineb (2g/litre) at tasseling stage."
        },
        {
            "name": "Fall Armyworm (இலைப்புழு)",
            "symptoms": "Ragged feeding on leaves; frass in whorls; window pane feeding by young larvae.",
            "treatment": "Apply Emamectin benzoate (0.4g/litre) or Spinosad (0.5ml/litre) in whorl."
        },
        {
            "name": "Stem Borer (தண்டு துளைப்பான்)",
            "symptoms": "Dead heart in young plants; boreholes and frass in stalk; broken tassel.",
            "treatment": "Apply Carbofuran granules (3kg/acre) in whorl. Spray Chlorpyrifos (2ml/litre)."
        },
        {
            "name": "Common Rust (சாதாரண துரு)",
            "symptoms": "Brick-red oval pustules scattered on both sides of leaves.",
            "treatment": "Spray Mancozeb (2.5g/litre) or Propiconazole (1ml/litre) at early infection."
        }
    ],

    "Tomato / தக்காளி": [
        {
            "name": "Early Blight (கருகல் நோய்)",
            "symptoms": "Small brown spots with concentric rings (target board pattern) on older leaves.",
            "treatment": "Spray Mancozeb (2g/litre) or Chlorothalonil (2g/litre). Maintain proper spacing."
        },
        {
            "name": "Late Blight (தாமத கருகல்)",
            "symptoms": "Water-soaked pale green to brown patches on leaves; white mold on undersides.",
            "treatment": "Spray Metalaxyl + Mancozeb (2g/litre) or Cymoxanil (1g/litre) immediately."
        },
        {
            "name": "Fusarium Wilt (வாடல் நோய்)",
            "symptoms": "Yellowing of lower leaves, one-sided wilting; brown discolouration inside stem.",
            "treatment": "Soil drench with Carbendazim (1g/litre). Use Trichoderma viride in nursery."
        },
        {
            "name": "Tomato Leaf Curl Virus (இலை சுருட்டு நோய்)",
            "symptoms": "Upward curling of leaves, yellowing, stunted growth, fewer fruits.",
            "treatment": "Control whitefly with Imidacloprid (0.5ml/litre). Use yellow sticky traps."
        },
        {
            "name": "Fruit Borer (காய் துளைப்பான்)",
            "symptoms": "Round holes in fruits; frass visible; damaged fruits prone to secondary rot.",
            "treatment": "Spray Spinosad (0.5ml/litre) or Emamectin benzoate (0.5g/litre). Use pheromone traps."
        }
    ],

    "Small Onion / சின்ன வெங்காயம்": [
        {
            "name": "Purple Blotch (ஊதா புள்ளி நோய்)",
            "symptoms": "Small white sunken spots that enlarge to purple lesions with yellow margins.",
            "treatment": "Spray Mancozeb (2g/litre) or Iprodione (1.5g/litre) at 10-day intervals."
        },
        {
            "name": "Stemphylium Blight (இலை கருகல்)",
            "symptoms": "Small yellowish-orange spots turning brown; blighting of leaf tips.",
            "treatment": "Spray Mancozeb + Carbendazim combination (2g/litre). Avoid excess nitrogen."
        },
        {
            "name": "Basal Rot (அடி அழுகல்)",
            "symptoms": "Yellowing and wilting of leaves; rotting of bulb base with white mycelium.",
            "treatment": "Treat bulbs with Carbendazim (2g/litre) before planting. Improve soil drainage."
        },
        {
            "name": "Thrips (தும்பி பூச்சி)",
            "symptoms": "Silvery streaks and distortion of young leaves; scarring of foliage.",
            "treatment": "Spray Fipronil (1.5ml/litre) or Spinosad (0.5ml/litre). Use blue sticky traps."
        },
        {
            "name": "Downy Mildew (வெண்தூள் நோய்)",
            "symptoms": "Pale greenish to violet downy growth on leaves; leaves collapse in humid conditions.",
            "treatment": "Spray Metalaxyl + Mancozeb (2.5g/litre). Ensure good air circulation."
        }
    ],

    "Chilli / மிளகாய்": [
        {
            "name": "Anthracnose / Die Back (திடீர் வாடல்)",
            "symptoms": "Sunken dark lesions on fruits; twigs die back from tip downward.",
            "treatment": "Spray Carbendazim (1g/litre) or Copper Oxychloride (2.5g/litre) regularly."
        },
        {
            "name": "Chilli Mosaic Virus (மொசைக் நோய்)",
            "symptoms": "Mosaic yellowing pattern on leaves; leaf distortion and stunted growth.",
            "treatment": "Control aphid vectors with Dimethoate (2ml/litre). Remove infected plants."
        },
        {
            "name": "Powdery Mildew (வெண்தூள் நோய்)",
            "symptoms": "White powdery coating on leaves and stems; leaves curl and drop.",
            "treatment": "Spray Wettable Sulphur (3g/litre) or Triadimefon (1g/litre)."
        },
        {
            "name": "Fruit Borer (காய் துளைப்பான்)",
            "symptoms": "Small holes in fruits; premature colour change and dropping of fruits.",
            "treatment": "Spray Emamectin benzoate (0.5g/litre) or Cypermethrin (1ml/litre). Use pheromone traps."
        },
        {
            "name": "Damping Off (நாற்று அழுகல்)",
            "symptoms": "Seedlings collapse at soil level; brown water-soaked lesion at stem base.",
            "treatment": "Drench nursery with Copper Oxychloride (2.5g/litre). Avoid over-watering."
        }
    ],

    "Tapioca / மரவள்ளிக்கிழங்கு": [
        {
            "name": "Cassava Mosaic Virus (மொசைக் நோய்)",
            "symptoms": "Mosaic chlorosis on leaves, leaf distortion, reduced leaf size and yield.",
            "treatment": "Use virus-free planting material. Control whitefly with Imidacloprid (0.5ml/litre)."
        },
        {
            "name": "Bacterial Blight (கருகல் நோய்)",
            "symptoms": "Angular water-soaked leaf spots, wilting of shoot tips, stem cankers with gum.",
            "treatment": "Use clean planting material. Spray Copper Oxychloride (2.5g/litre)."
        },
        {
            "name": "Root Rot (வேர் அழுகல்)",
            "symptoms": "Wilting and yellowing; tubers turn brown and soft; foul-smelling decay.",
            "treatment": "Improve drainage. Dip stakes in Carbendazim (1g/litre) before planting."
        },
        {
            "name": "Whitefly (வெள்ளை ஈ)",
            "symptoms": "Yellowing and curling of leaves; sticky honeydew; black sooty mold on leaves.",
            "treatment": "Spray Imidacloprid (0.5ml/litre) or Neem oil (5ml/litre) at 10-day intervals."
        },
        {
            "name": "Scale Insect (தராசு பூச்சி)",
            "symptoms": "Waxy whitish scales on stem and undersides of leaves; plant weakens.",
            "treatment": "Spray Dimethoate (2ml/litre) or Quinalphos (2ml/litre). Remove heavily infected stems."
        }
    ]
}