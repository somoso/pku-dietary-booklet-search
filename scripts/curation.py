"""Hand-made decisions applied on top of data/raw.json by build_foods.py.

Colours and weights for listed foods always come from raw.json; they are never
retyped here. This file holds: repairs to typesetting errors, friendlier names,
search aliases, notes (each with its booklet page) and foods that the booklet
mentions only in running text.
"""

# ---------------------------------------------------------------- repairs
# One food printed across two lines as if it were two foods.
JOIN = [
    (12, ("Banana", "Blossom"), "Banana blossom"),
    (12, ("Longan", "Fruit"), "Longan fruit"),
    (13, ("Cassava", "Crisps*"), "Cassava crisps"),
    (13, ("Lotus", "Roots"), "Lotus roots"),
    (13, ("Sunblush", "Tomatoes"), "Sunblush tomatoes"),
    (13, ("Turmeric", "Root"), "Turmeric root"),
    (13, ("Water", "Chestnuts"), "Water chestnuts"),
    (13, ("White", "Asparagus"), "White asparagus"),
]
# Two foods run together on one line.
SPLIT = {
    (14, "Mannitol saccharin – E954"): ["Mannitol", "Saccharin – E954"],
    (15, "Sago Tapioca and tapioca starch – NOT ready to serve milk puddings including sago and tapioca"): [
        "Sago – NOT ready to serve milk puddings including sago and tapioca",
        "Tapioca and tapioca starch – NOT ready to serve milk puddings including sago and tapioca"],
}
OTHER_CORRECTIONS = [
    dict(page=11, printed="Second list headed “Potatoes” (acai berry powder, ackee … yams)",
         shown="Filed under fruit or vegetables",
         reason="The heading looks like a misprint: none of these foods are potatoes. Weights are unchanged."),
    dict(page=12, printed="Dragon fruit crisps – apple, pineapple (green list)",
         shown="Dragon fruit (green) and Fruit crisps (amber, check the label)",
         reason="This looks like two entries run together. Page 15 says fruit crisps such as melon or "
                "pineapple should be counted as exchanges, so the more cautious reading is used."),
]

# ------------------------------------------------------------- categories
SECTION_CATEGORY = {
    (10, "POTATOES"): "Potatoes",
    (10, "EVERYDAY VEGETABLES"): "Vegetables",
    (10, "FRUITS – ALL RAW WEIGHTS"): "Fruit",
    (10, "MISCELLANEOUS"): "Baking & starches",
    (10, "DAIRY"): "Dairy & eggs",
    (11, "POTATOES"): "Vegetables",
    (12, "FRUIT"): "Fruit",
    (13, "VEGETABLES"): "Vegetables",
    (13, "SUGAR"): "Sugar & sweets",
    (14, "ARTIFICIAL SWEETENERS"): "Sweeteners",
    (14, "BAKING INGREDIENTS"): "Baking & starches",
    (14, "FATS"): "Fats & oils",
    (14, "FOOD ESSENCES & COLOURINGS"): "Baking & starches",
    (14, "HERBS, SPICES & CONDIMENTS"): "Herbs, spices & sauces",
    (15, "PLANTS & CEREALS"): "Baking & starches",
    (15, "SUGAR, SWEETS & DESSERTS"): "Sugar & sweets",
    (16, "LOW PROTEIN PRESCRIPTION FOODS"): "Prescription foods",
}

# --------------------------------------------------- notes for whole sections
_RX = [("Only available on prescription from your GP. The ordinary version of this food is not exchange-free.", 2),
       ("New orders can take up to four weeks, so keep enough in stock.", 16)]
SECTION_NOTES = {
    (10, "POTATOES"): [("Weigh after cooking unless otherwise stated.", 10)],
    (10, "EVERYDAY VEGETABLES"): [("Weigh after cooking unless otherwise stated.", 10)],
    (10, "FRUITS – ALL RAW WEIGHTS"): [("This is the raw weight.", 10)],
    (11, "POTATOES"): [("Weigh after cooking unless otherwise stated.", 10)],
    (12, "FRUIT"): [("The fruit list covers fresh, frozen, tinned, raw, puréed, cooked in sugar and dried, except where stated.", 12)],
    (13, "VEGETABLES"): [("The vegetable list covers fresh, frozen, tinned, raw and puréed, except where stated.", 13)],
    (13, "SUGAR"): [("Be aware of low calorie sugars – these may contain aspartame.", 13)],
    (16, "LOW PROTEIN PRESCRIPTION FOODS"): _RX,
}

# ------------------------------------------------- per-food overrides
# (page, text as printed, after JOIN/SPLIT) -> changes
_COATED = ("Look out for coated vegetables such as chips or wedges. A wheat or rice flour coating contains protein, so work out the exchange from the label.", 11)
_VEGCRISP = ("Vegetable crisps are not exchange-free, even when homemade. Turning vegetables into crisps concentrates the phenylalanine.", 15)
_MEATY = ("A useful exchange-free “meat replacement” in stews, casseroles and curries.", 23)
_POTATO = ("A useful exchange-free replacement for potato.", 23)
_CORN = ("Not the same as baby corn, which is exchange-free.", 15)
_PUD = ("This does not include ready-to-serve milk puddings such as sago or tapioca pudding.", 15)
_SPICE = ("Curry powders, mustard powder and spices are high in protein, but count as exchange-free because only small amounts are used.", 15)

FOOD = {
    (10, "Boiled"): dict(name="Boiled potatoes", aliases=["new potatoes"]),
    (10, "Canned new potatoes – drained weight"): dict(name="Canned new potatoes", state="drained weight", aliases=["tinned potatoes"], drop_section_notes=True),
    (10, "Chips – uncoated"): dict(name="Chips, uncoated", aliases=["fries", "french fries"], notes=[_COATED]),
    (10, "Croquette"): dict(name="Potato croquettes"),
    (10, "Mashed – no milk"): dict(name="Mashed potato, no milk", aliases=["mash"], notes=[("This weight is for mash made without milk.", 10)]),
    (10, "Instant mashed potato – dry powder weight"): dict(name="Instant mashed potato", state="dry powder weight", aliases=["smash", "instant mash"], drop_section_notes=True),
    (10, "Jacket"): dict(name="Jacket potato", aliases=["baked potato"]),
    (10, "Roast"): dict(name="Roast potatoes"),
    (10, "Asparagus"): dict(notes=[("White asparagus is listed separately, as exchange-free.", 13)]),
    (10, "Baby Spinach"): dict(name="Baby spinach"),
    (10, "Broad beans"): dict(aliases=["fava beans"]),
    (10, "Broccoli – all types"): dict(name="Broccoli", notes=[("Applies to all types.", 10)], aliases=["tenderstem", "purple sprouting"]),
    (10, "Cavolo Nero (black kale)"): dict(name="Cavolo nero", aliases=["black kale", "tuscan kale"]),
    (10, "Chard (rainbow and ruby)"): dict(name="Chard", notes=[("Applies to rainbow and ruby chard.", 10)], aliases=["swiss chard"]),
    (10, "Chestnuts"): dict(notes=[("Water chestnuts are a different food and are exchange-free.", 13)]),
    (10, "Corn on the cob"): dict(notes=[_CORN], aliases=["sweetcorn", "maize"]),
    (10, "Mange tout"): dict(aliases=["mangetout", "snow peas"]),
    (10, "Peas and petit pois"): dict(aliases=["garden peas"]),
    (10, "Rocket – raw weight"): dict(name="Rocket", state="raw weight", aliases=["arugula"], drop_section_notes=True),
    (10, "Spring greens"): dict(aliases=["collard greens"]),
    (10, "Sundried tomatoes"): dict(aliases=["sun-dried"], notes=[("Sunblush tomatoes are listed separately, as exchange-free.", 13)]),
    (10, "Sweetcorn kernels"): dict(notes=[_CORN], aliases=["corn"]),
    (10, "Sweet potato fries with coating"): dict(name="Sweet potato fries, coated", notes=[_COATED, ("Plain sweet potato is exchange-free.", 13)]),
    (10, "Figs"): dict(state="raw weight", drop_section_notes=True),
    (10, "Passion fruit"): dict(state="raw weight", drop_section_notes=True),
    (10, "Aquafaba (chickpea water)"): dict(name="Aquafaba", aliases=["chickpea water"], notes=[("This is the liquid from chickpeas.", 10)]),
    (10, "Cow’s milk"): dict(aliases=["cows milk", "dairy milk"]),
    (10, "Sour cream or crème fraiche"): dict(name="Sour cream or crème fraîche", aliases=["soured cream"]),
    (11, "Acai berry powder"): dict(name="Açaí berry powder", category="Fruit", drop_section_notes=True),
    (11, "Ackee"): dict(category="Fruit"),
    (11, "Beansprouts"): dict(aliases=["bean sprouts"]),
    (11, "Tat soi"): dict(aliases=["tatsoi"]),
    (11, "Kalettes"): dict(aliases=["flower sprouts"]),
    (11, "Whole hearts of palm"): dict(name="Hearts of palm, whole", aliases=["palm hearts"]),
    (11, "Romanesco"): dict(aliases=["roman cauliflower"]),
    (12, "Candied Angelica"): dict(name="Candied angelica"),
    (12, "Currants – black, red, white"): dict(name="Currants", aliases=["blackcurrants", "redcurrants", "white currants"], notes=[("Applies to blackcurrants, redcurrants and white currants.", 12)]),
    (12, "Dragon fruit crisps – apple, pineapple"): dict(
        name="Dragon fruit", aliases=["pitaya"], drop_subnote=True,
        flag="The booklet prints this as “Dragon fruit crisps – apple, pineapple”, which looks like two entries run together. We have listed dragon fruit as green. Check with your dietitian if unsure."),
    (12, "Fruit pie filling"): dict(aliases=["pie filling"]),
    (12, "Fruit mincemeat"): dict(aliases=["mince pie filling"]),
    (12, "Jackfruit"): dict(notes=[_MEATY]),
    (12, "Longan fruit"): dict(aliases=["dragon eye"]),
    (12, "Melon – all varieties"): dict(name="Melon", notes=[("Applies to all varieties.", 12), ("Melon crisps should be counted as an exchange food.", 15)], aliases=["cantaloupe", "honeydew", "galia"]),
    (12, "Papaya (Paw paw)"): dict(name="Papaya", aliases=["paw paw", "pawpaw"]),
    (12, "Physalis"): dict(aliases=["cape gooseberry"]),
    (12, "Pineapple"): dict(notes=[("Pineapple crisps should be counted as an exchange food.", 15)]),
    (12, "Prickly Pear"): dict(name="Prickly pear", aliases=["cactus fruit"]),
    (12, "Sharon fruit"): dict(aliases=["persimmon", "kaki"]),
    (12, "Star fruit"): dict(aliases=["carambola"]),
    (12, "Tamarillo"): dict(aliases=["tree tomato"]),
    (12, "Kiwi fruit"): dict(aliases=["kiwifruit"]),
    (13, "Artichoke – globe, Jerusalem"): dict(name="Artichoke", notes=[("Applies to globe and Jerusalem artichokes.", 13)], aliases=["globe artichoke", "jerusalem artichoke"]),
    (13, "Aubergine"): dict(notes=[_MEATY], aliases=["eggplant", "brinjal"]),
    (13, "Baby corn"): dict(notes=[("Not the same as sweetcorn kernels or corn on the cob, which are both exchange foods.", 15)]),
    (13, "Beetroot"): dict(aliases=["beet"]),
    (13, "Cassava"): dict(aliases=["yuca", "manioc"]),
    (13, "Cassava crisps"): dict(category="Snacks & ready foods", drop_section_notes=True,
        aliases=["chips", "tapioca crisps"], notes=[("Check for aspartame in flavoured cassava crisps.", 13),
        ("Crisps made from tapioca or cassava do not need to be weighed if all the ingredients are exchange-free. Ask your dietitian to check for you.", 22)]),
    (13, "Celeriac"): dict(aliases=["celery root"]),
    (13, "Chayote"): dict(aliases=["christophine", "cho cho"]),
    (13, "Courgette"): dict(aliases=["zucchini"]),
    (13, "Dudhi"): dict(aliases=["bottle gourd", "lauki", "calabash"]),
    (13, "Eddoes"): dict(notes=[_POTATO]),
    (13, "Gherkin"): dict(aliases=["pickle", "pickled cucumber"]),
    (13, "Green beans - dwarf, French, runner"): dict(name="Green beans", notes=[("Applies to dwarf, French and runner beans.", 13)], aliases=["french beans", "runner beans", "dwarf beans"]),
    (13, "Karela"): dict(aliases=["bitter melon", "bitter gourd"]),
    (13, "Kohl rabi"): dict(aliases=["kohlrabi"]),
    (13, "Mooli"): dict(aliases=["daikon", "white radish"]),
    (13, "Mushrooms"): dict(notes=[_MEATY]),
    (13, "Okra (Ladies’ fingers)"): dict(name="Okra", aliases=["ladies fingers", "bhindi"]),
    (13, "Onion"): dict(notes=[("Crispy onions should be counted as an exchange food.", 15)]),
    (13, "Pak choi"): dict(aliases=["bok choy"]),
    (13, "Parsnips"): dict(notes=[_POTATO]),
    (13, "Peppers – all colours"): dict(name="Peppers", notes=[("Applies to all colours.", 13)], aliases=["bell pepper", "capsicum"]),
    (13, "Pickled vegetables – e.g.: onion, gherkins, red cabbage"): dict(name="Pickled vegetables", notes=[("For example onion, gherkins and red cabbage.", 13)], aliases=["pickled onion", "pickled red cabbage"]),
    (13, "Savoy Cabbage"): dict(name="Savoy cabbage"),
    (13, "Squash – butternut squash, acorn squash spaghetti squash"): dict(name="Squash", notes=[("Applies to butternut, acorn and spaghetti squash.", 13), ("Butternut squash is a useful exchange-free replacement for potato.", 23)], aliases=["butternut squash", "acorn squash", "spaghetti squash"]),
    (13, "Swede"): dict(aliases=["rutabaga", "neeps"]),
    (13, "Sunblush tomatoes"): dict(notes=[("Sundried tomatoes are different: they are an exchange food.", 10)]),
    (13, "Sweet potato"): dict(notes=[_POTATO, ("Coated sweet potato fries are an exchange food.", 10)]),
    (13, "Water chestnuts"): dict(notes=[("Ordinary chestnuts are different: they are an exchange food.", 10)]),
    (13, "White asparagus"): dict(notes=[("Other asparagus is an exchange food.", 10)]),
    (13, "Brown"): dict(name="Brown sugar"),
    (13, "Cane"): dict(name="Cane sugar"),
    (13, "Caster"): dict(name="Caster sugar"),
    (13, "Demerara"): dict(name="Demerara sugar"),
    (13, "Glucose"): dict(aliases=["dextrose"]),
    (13, "Granulated"): dict(name="Granulated sugar"),
    (13, "Icing sugar"): dict(aliases=["powdered sugar"]),
    (13, "Muscovado"): dict(name="Muscovado sugar"),
    (13, "White"): dict(name="White sugar"),
    (14, "Acesulfame K – E950"): dict(name="Acesulfame K (E950)"),
    (14, "Cyclamate – E952"): dict(name="Cyclamate (E952)"),
    (14, "Saccharin – E954"): dict(name="Saccharin (E954)"),
    (14, "Sucralose – E955"): dict(name="Sucralose (E955)"),
    (14, "Stevia or steviol glycosides"): dict(name="Stevia", aliases=["steviol glycosides"]),
    (14, "Bicarbonate of soda"): dict(aliases=["baking soda"]),
    (14, "Psyllium fibre and Psyllium husks"): dict(name="Psyllium fibre and husks"),
    (14, "Vegetable fats and oils – liquid, solid"): dict(name="Vegetable fats and oils", notes=[("Applies to liquid and solid fats.", 14)], aliases=["olive oil", "sunflower oil", "cooking oil"]),
    (14, "Food colourings – gels, liquids, pastes"): dict(name="Food colourings", notes=[("Applies to gels, liquids and pastes.", 14)]),
    (14, "Food flavourings e.g. Almond essence, Peppermint, Vanilla"): dict(name="Food flavourings", notes=[("For example almond essence, peppermint and vanilla.", 14)], aliases=["vanilla essence", "almond essence", "peppermint essence"]),
    (14, "All herbs and spices – fresh and dried, such as basil, oregano, sage, rosemary"): dict(name="Herbs and spices", notes=[("All herbs and spices, fresh and dried, such as basil, oregano, sage and rosemary.", 14), _SPICE], aliases=["basil", "oregano", "sage", "rosemary", "parsley", "coriander", "cumin", "paprika"]),
    (14, "Coconut Aminos (similar to soya sauce)"): dict(name="Coconut aminos", notes=[("Similar to soya sauce.", 14)]),
    (14, "Soya Sauces if contain 1.5 g protein/100 ml or below"): dict(name="Soya sauce, low protein only", notes=[("Exchange-free only if it contains 1.5 g protein per 100 ml or below. Check the label.", 14)], aliases=["soy sauce"], conditional=True),
    (15, "Cornflour/Maize starch (*but not cornmeal)"): dict(name="Cornflour (maize starch)", notes=[("This does not include cornmeal.", 15)], aliases=["cornstarch"]),
    (15, "Custard powder – traditional (ingredients will be cornflour, sugar, flavouring and colour)"): dict(name="Custard powder, traditional", notes=[("Traditional powder only: the ingredients will be cornflour, sugar, flavouring and colour.", 15)], conditional=True),
    (15, "Konnyaku - sometimes used to make noodles and rice"): dict(name="Konnyaku", notes=[("Sometimes used to make noodles and rice.", 15)], aliases=["konjac", "shirataki"]),
    (15, "Sago – NOT ready to serve milk puddings including sago and tapioca"): dict(name="Sago", notes=[_PUD]),
    (15, "Tapioca and tapioca starch – NOT ready to serve milk puddings including sago and tapioca"): dict(name="Tapioca and tapioca starch", notes=[_PUD]),
    (15, "Candy floss"): dict(aliases=["cotton candy"]),
    (15, "Flavour straws"): dict(notes=[("Choose ones without milk or aspartame.", 15)], conditional=True),
    (15, "Fruit sorbets"): dict(aliases=["sorbet"]),
    (15, "Milkshake syrups, powders and flavour straws without milk or aspartame"): dict(name="Milkshake syrups and powders", notes=[("Only those without milk or aspartame.", 15)], conditional=True),
    (15, "Rock"): dict(name="Rock (sweets)", aliases=["seaside rock"]),
    (15, "Vegetarian jellies – without gelatine and check the label for aspartame"): dict(name="Vegetarian jellies", notes=[("Only those without gelatine. Check the label for aspartame.", 15), ("Vegetarian setting agents include gellan, carrageenan, locust, carob and xanthan bean gum.", 22)], aliases=["jelly"], conditional=True),
    (16, "Low protein pasta e.g. lasagne and spaghetti"): dict(name="Low protein pasta", notes=[("For example lasagne and spaghetti.", 16)], aliases=["lasagne", "spaghetti"]),
    (16, "Low protein dessert mixes/custard, dessert pots"): dict(name="Low protein desserts and custard", notes=[("Dessert mixes, custard and dessert pots.", 16)]),
    (16, "Low protein bread and breadcrumbs"): dict(notes=[("Fresh low protein bread has a short shelf life. Freeze it straight after delivery, for no longer than three months.", 17)]),
}

# ---------------------------------------------- foods taken from running text
# Every use of `rows` marks those raw.json rows as covered.
_LABEL_WHY = "The booklet gives no fixed weight. Use the protein value on the label."


def red(name, category, page, *notes, aliases=(), rows=()):
    return dict(name=name, category=category, light="red", page=page,
                notes=[n if isinstance(n, tuple) else (n, page) for n in notes],
                aliases=list(aliases), rows=list(rows))


def label(name, category, page, *notes, aliases=(), rows=(), flag=None):
    d = red(name, category, page, *notes, aliases=aliases, rows=rows)
    return {**d, "light": "amber", "exchange": dict(type="label"), "flag": flag}


def weighed(name, category, page, amount, unit, state, *notes, aliases=()):
    d = red(name, category, page, *notes, aliases=aliases)
    return {**d, "light": "amber", "exchange": dict(type="measured", amount=amount, unit=unit, state=state)}


def green(name, category, page, *notes, aliases=(), conditional=False):
    return {**red(name, category, page, *notes, aliases=aliases), "light": "green", "conditional": conditional}


_MEAT = (9, "All varieties, including beef, lamb, pork, ham, bacon, chicken, turkey, duck and game.")
_OFFAL = (9, "Offal e.g. liver, tongue, kidney.")
_CAN = (9, "Canned meat e.g. corned beef. Meat products e.g. sausages, beef or chicken burgers, meat paste, meat pies.")
_FISH = (9, "All varieties, including shellfish, frozen or tinned fish.")
_EGG = (9, "All varieties, including liquid pasteurised egg.")
_CHEESE = (9, "All dairy-based cheese, including cheese spreads.")
_VEGAN = (9, "Some vegan or “Free from” cheese is suitable. Check protein on food labelling for protein content.")
_NUT = (9, "All varieties, including marzipan (almond paste).")
_FLOUR = (9, "Bread, pasta, cakes and biscuits.")
_SOYA = (9, "Foods made from soya.")
_ALLMEAT = "All varieties of meat should be avoided."
_RXALT = ("A low protein version is available on prescription.", 16)
_ADDED = ("Some foods have added protein such as pea or lentil protein. Always check the label.", 11)

EXTRA = [
    *[red(n, "Meat & fish", 9, _ALLMEAT, aliases=a, rows=[_MEAT]) for n, a in [
        ("Beef", ["steak", "mince", "meat"]), ("Lamb", ["meat"]), ("Pork", ["meat"]), ("Ham", ["meat"]),
        ("Bacon", ["meat"]), ("Chicken", ["poultry", "meat"]), ("Turkey", ["poultry", "meat"]),
        ("Duck", ["poultry", "meat"]), ("Game", ["venison", "pheasant", "rabbit", "meat"])]],
    red("Offal", "Meat & fish", 9, "For example liver, tongue and kidney.", aliases=["liver", "tongue", "kidney"], rows=[_OFFAL]),
    red("Canned meat", "Meat & fish", 9, "For example corned beef.", aliases=["corned beef", "tinned meat", "spam"], rows=[_CAN]),
    red("Sausages", "Meat & fish", 9, aliases=["hot dog"], rows=[_CAN]),
    red("Burgers", "Meat & fish", 9, "Beef and chicken burgers.", ("Low protein burger mixes are available on prescription.", 16), aliases=["beef burger", "chicken burger", "hamburger"], rows=[_CAN]),
    red("Meat paste", "Meat & fish", 9, rows=[_CAN]),
    red("Meat pies", "Meat & fish", 9, rows=[_CAN]),
    red("Fish", "Meat & fish", 9, "All varieties, including frozen and tinned fish.", aliases=["tuna", "salmon", "cod", "haddock", "sardines", "fish fingers"], rows=[_FISH]),
    red("Shellfish", "Meat & fish", 9, "All varieties of fish should be avoided, including shellfish.", aliases=["prawns", "crab", "mussels", "lobster", "shrimp"], rows=[_FISH]),
    red("Eggs", "Dairy & eggs", 9, "All varieties, including liquid pasteurised egg.", ("Low protein egg replacer is available on prescription.", 16), rows=[_EGG]),
    red("Cheese", "Dairy & eggs", 9, "All dairy-based cheese, including cheese spreads.", aliases=["cheddar", "mozzarella", "cheese spread", "cream cheese"], rows=[_CHEESE]),
    label("Vegan or “free from” cheese", "Dairy & eggs", 9, "Some vegan or “free from” cheese is suitable. Check the protein content on the label.", aliases=["dairy free cheese", "plant based cheese"], rows=[_VEGAN]),
    red("Nuts", "Nuts, seeds & soya", 9, "All varieties.", aliases=["peanuts", "almonds", "cashews", "walnuts", "hazelnuts", "peanut butter"], rows=[_NUT]),
    red("Seeds", "Nuts, seeds & soya", 9, "All varieties.", aliases=["sunflower seeds", "pumpkin seeds", "sesame", "chia"], rows=[_NUT]),
    red("Marzipan", "Nuts, seeds & soya", 9, "Marzipan is almond paste.", aliases=["almond paste"], rows=[_NUT]),
    red("Flour", "Bread, pasta & cereals", 9, "Avoid flour and foods containing it.", _RXALT, aliases=["wheat"], rows=[_FLOUR]),
    red("Bread", "Bread, pasta & cereals", 9, "Made with flour.", _RXALT, aliases=["toast", "rolls"], rows=[_FLOUR]),
    red("Pasta", "Bread, pasta & cereals", 9, "Made with flour.", _RXALT, aliases=["spaghetti", "lasagne", "macaroni"], rows=[_FLOUR]),
    red("Cakes", "Bread, pasta & cereals", 9, "Made with flour.", _RXALT, rows=[_FLOUR]),
    red("Biscuits", "Bread, pasta & cereals", 9, "Made with flour.", _RXALT, aliases=["cookies"], rows=[_FLOUR]),
    red("Soya foods", "Nuts, seeds & soya", 9, "Foods made from soya.", ("Soya sauce is an exception if it has 1.5 g protein per 100 ml or below.", 14), aliases=["soy", "soybeans", "edamame", "soya milk", "soy milk"], rows=[_SOYA]),
    red("Quorn", "Nuts, seeds & soya", 9, aliases=["mycoprotein"], rows=[(9, "")]),
    red("Tofu", "Nuts, seeds & soya", 9, aliases=["bean curd"], rows=[(9, "")]),
    red("Goji berries", "Fruit", 9, rows=[(9, "")]),
    red("Aspartame (E951)", "Sweeteners", 9,
        ("Aspartame contains phenylalanine and should not be taken.", 20),
        ("Found in some fizzy drinks, squashes, cordials, alcoholic drinks, puddings, jellies, ice lollies, ice pops, crisps, chewing gums and mints.", 20),
        ("Also in some tabletop and granulated sweeteners, such as Canderel, Flix and Silver Spoon’s “Half Spoon”.", 20),
        ("Labels will say “Aspartame”, “E951” or “Contains a source of phenylalanine”.", 20),
        ("Some medicines contain it too. Check the patient information sheet or ask your pharmacist.", 20),
        aliases=["canderel", "flix", "half spoon", "diet drinks", "fizzy drinks", "chewing gum", "squash drink"], rows=[(9, "")]),
    red("Gelatine", "Baking & starches", 22, "Best avoided, as it is high in protein.",
        "Jellies thickened with gelatine contain more than 0.5 g protein per 100 g and are best avoided.",
        "Sweets with added gelatine are exchange-free if they contain 0.5 g protein per 100 g or less.", aliases=["gelatin", "jelly"]),

    weighed("Rice, uncooked", "Bread, pasta & cereals", 23, 14, "g", "uncooked weight", "Traditional rice, such as basmati, long grain, paella and brown.", aliases=["basmati", "long grain", "brown rice", "raw rice", "dry rice"]),
    weighed("Rice, boiled", "Bread, pasta & cereals", 23, 40, "g", "cooked weight", "Traditional rice, boiled.", aliases=["cooked rice", "basmati", "long grain", "brown rice"]),
    label("Rice, precooked", "Bread, pasta & cereals", 23, "For microwave or boil-in-the-bag rice, use the protein content on the product label (cooked or uncooked).", aliases=["microwave rice", "boil in the bag"]),
    weighed("Cornflakes (Harvest Morn)", "Bread, pasta & cereals", 5, 14, "g", None, "An example for this brand. Other cereals vary, so check the label.", aliases=["corn flakes", "cereal"]),
    weighed("Rice Krispies", "Bread, pasta & cereals", 7, 14, "g", None, "Worked example: 7 g protein per 100 g, so 100 ÷ 7 = 14.3.", "Recipes change, so check the label.", aliases=["cereal"]),
    weighed("Spaghetti hoops in tomato sauce", "Snacks & ready foods", 7, 59, "g", None, "Worked example: 1.7 g protein per 100 g, so 100 ÷ 1.7 = 59.", "Recipes change, so check the label.", aliases=["tinned spaghetti"]),
    weighed("Curry sauce mix (McDonnells)", "Herbs, spices & sauces", 23, 60, "ml", "as prepared", "An easy hot sauce that needs only water.", aliases=["mcdonnell's", "mcdonells"]),
    label("Breakfast cereals", "Bread, pasta & cereals", 11, "Use the protein value per 100 g on the label to work out the exchange amount.", aliases=["porridge", "oats", "muesli"]),
    label("Yoghurt", "Dairy & eggs", 11, "Use the protein value per 100 g on the label to work out the exchange amount.", aliases=["yogurt"]),
    label("Ice cream", "Dairy & eggs", 11, "Use the protein value per 100 g on the label to work out the exchange amount."),
    label("Coconut products", "Snacks & ready foods", 11, "Use the protein value per 100 g on the label to work out the exchange amount.", aliases=["coconut milk", "coconut cream", "coconut yoghurt"]),
    label("Crisps", "Snacks & ready foods", 22, "Check the protein for each packet. Many contain 1 exchange per bag and some only 0.5, but others may be much higher.", "Check that aspartame is not added.", ("No need to weigh if already packed as a pre-measured portion.", 11), aliases=["potato crisps", "chips"]),
    label("Popcorn", "Snacks & ready foods", 11, "No need to weigh if already packed as a pre-measured portion."),
    label("Vegetable crisps", "Snacks & ready foods", 15, _VEGCRISP, aliases=["veg crisps", "beetroot crisps", "parsnip crisps", "kale crisps"]),
    label("Fruit crisps", "Snacks & ready foods", 15, "Fruit crisps such as melon or pineapple should be counted as exchange foods.", aliases=["apple crisps", "pineapple crisps", "melon crisps"],
          flag="The booklet is inconsistent: page 12 (green list) prints “Dragon fruit crisps – apple, pineapple”, but page 15 says to count fruit crisps as exchanges. We show the more cautious advice. Check with your dietitian."),
    label("Crispy onions", "Snacks & ready foods", 15, "Should be counted as an exchange food.", aliases=["fried onions"]),
    label("Coated chips and wedges", "Potatoes", 11, "May be coated with wheat or rice flour, which contains protein. Calculate them as exchange foods.", aliases=["potato wedges", "fries"]),
    label("Plant milks and creams", "Dairy & eggs", 22, "Any milk product, plant or animal, with more than 0.1 g protein per 100 ml must be measured as an exchange food.", aliases=["oat milk", "almond milk", "coconut milk", "rice milk", "dairy free milk", "plant milk"]),
    label("Coffee whiteners and non-dairy creams", "Dairy & eggs", 22, "Useful store cupboard items. Protein varies from product to product, so check the label.", aliases=["coffee mate", "creamer"]),
    label("Cereal bars", "Snacks & ready foods", 22, "Several useful bars are 1, 1.5 or 2 exchanges each.", "Some may contain gelatine but are suitable provided they are counted as exchange foods."),
    label("Vegetable cup soups", "Snacks & ready foods", 22, "Many vegetable Cup a Soups contain 1 to 1.5 exchanges per sachet. Check the label.", aliases=["cup a soup", "instant soup"]),
    label("Ready-made puddings", "Snacks & ready foods", 23, "Calculate the protein content for each dessert, for example meringue or brandy snap.", "Useful to serve with fruit, sorbet, plant ice cream, fruit syrups or exchange-free jelly.", aliases=["meringue", "brandy snap", "dessert"]),
    label("Vegetable pâté and spreads", "Snacks & ready foods", 23, "Pâtés such as mushroom, aubergine or roasted pepper are likely to contain exchange ingredients. Weigh them unless all the ingredients are exchange-free.", aliases=["pate", "mushroom pate"]),
    label("Curry paste", "Herbs, spices & sauces", 15, "May contain exchange ingredients. Check the label."),
    label("Foods with added pea or lentil protein", "Snacks & ready foods", 11, _ADDED, aliases=["pea protein", "lentil protein"]),

    green("Curry powder", "Herbs, spices & sauces", 15, _SPICE),
    green("Mustard powder", "Herbs, spices & sauces", 15, _SPICE),
    green("Tomato ketchup", "Herbs, spices & sauces", 23, "Usually exchange-free.", "If it contains wheat, rye or rice flour and more than 1 g protein per 100 g, weigh it as an exchange food.", aliases=["red sauce", "catsup"], conditional=True),
    green("Brown sauce", "Herbs, spices & sauces", 23, "Usually exchange-free.", "If it contains wheat, rye or rice flour and more than 1 g protein per 100 g, weigh it as an exchange food.", aliases=["hp sauce"], conditional=True),
    green("Tomato and vegetable sauces", "Herbs, spices & sauces", 19, "Exchange-free if all the ingredients are clearly exchange-free, even if the protein on the label suggests otherwise.", aliases=["pasta sauce", "lasagne sauce", "passata"], conditional=True),
    green("Fruit bars", "Snacks & ready foods", 19, "Exchange-free if all the ingredients are clearly exchange-free, even if the protein on the label suggests otherwise.", conditional=True),
    green("Sweets with a little gelatine", "Sugar & sweets", 22, "Exchange-free only if the protein content is 0.5 g per 100 g or less.", aliases=["jelly sweets", "gummies"], conditional=True),
    green("Chewy sweets", "Sugar & sweets", 19, "Exchange-free if all the ingredients are clearly exchange-free, even when no protein value is given.", conditional=True),
]

GUIDANCE = [
    ("What is an exchange?", "One exchange is the amount of food that contains 1 g of protein or 50 mg of phenylalanine. Your dietitian sets how many you have each day.", [5, 6]),
    ("Working it out from a label", "Divide 100 by the grams of protein in 100 g. Food with 1.7 g protein per 100 g gives 100 ÷ 1.7 = 59 g for one exchange. For fruit and vegetables, use the listed weights instead.", [5, 7]),
    ("Ingredients come first", "If every ingredient is clearly exchange-free, the food is exchange-free, even if the protein figure suggests otherwise. Vegetable crisps are the exception.", [19]),
    ("No nutrition information?", "If it contains exchange ingredients and has no protein figure, it is not appropriate to use until the protein is known.", [18]),
    ("Watch for aspartame", "Look for “Aspartame”, “E951” or “Contains a source of phenylalanine” on food, drink and medicines.", [20]),
    ("Keep checking", "Supermarket recipes can change without warning, so re-read labels on foods you buy often.", [11]),
]
