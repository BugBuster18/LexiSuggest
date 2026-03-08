"""
Dictionary Generator for AutocompleteAssistant
Generates a clean English word list from a curated vocabulary.

Strategy:
  1. Use a large base vocabulary of real English words (~4500+ root words)
  2. Apply conservative, linguistically-valid derivation rules only to
     words that are tagged as suitable for those derivations (verbs, nouns, adj)
  3. This produces ~20,000-30,000 realistic words

Output: data/dictionary.txt
No external libraries needed.
"""

import os

# ============================================================
# VERBS (can get: -s, -ed, -ing, -er, -ers, -tion, -ment)
# ============================================================
VERBS = [
    "abandon","absorb","accept","access","accompany","accomplish","account",
    "achieve","acknowledge","acquire","act","activate","adapt","add","address",
    "adjust","admire","admit","adopt","advance","advise","affect","afford",
    "agree","aim","alert","align","allow","alter","analyze","announce",
    "appeal","appear","apply","appoint","appreciate","approach","approve",
    "argue","arrange","arrest","arrive","ask","assert","assess","assign",
    "assist","associate","assume","assure","attach","attack","attempt",
    "attend","attract","avoid","award","bake","balance","ban","base","bat",
    "battle","bear","beat","become","begin","behave","believe","belong",
    "bend","benefit","bet","bind","bite","blame","blast","bleed","blend",
    "bless","block","blow","board","boil","bomb","bond","book","boost",
    "borrow","bother","bounce","box","brake","branch","break","breathe",
    "breed","bring","broadcast","brush","budget","build","burn","burst",
    "bury","buy","calculate","call","camp","cancel","capture","care","carry",
    "cash","cast","catch","cause","celebrate","challenge","change","channel",
    "charge","chase","chat","check","cheer","choose","circle","cite","claim",
    "clean","clear","climb","close","coach","code","collapse","collect",
    "combine","come","comfort","command","comment","commit","communicate",
    "compare","compete","complain","complete","compose","concentrate",
    "conclude","conduct","confirm","confront","connect","consider","consist",
    "constitute","construct","consult","consume","contact","contain",
    "continue","contract","contrast","contribute","control","convert",
    "convince","cook","cool","cooperate","cope","copy","correct","correspond",
    "cost","count","cover","crack","crash","create","criticize","cross",
    "crowd","crush","cry","cure","cut","cycle","damage","dance","dare",
    "deal","debate","decide","declare","decline","decorate","decrease",
    "defeat","defend","define","delay","deliver","demand","demonstrate",
    "deny","depend","deploy","deposit","derive","describe","desert","deserve",
    "design","desire","destroy","detect","determine","develop","devote",
    "differ","dig","direct","disappear","disappoint","discover","discuss",
    "dismiss","display","dispute","distinguish","distribute","divide","do",
    "dominate","doubt","draft","drag","draw","dream","dress","drift","drink",
    "drive","drop","dry","dump","earn","eat","edit","educate","elect",
    "eliminate","embrace","emerge","emit","employ","empower","enable",
    "encounter","encourage","end","endure","enforce","engage","engineer",
    "enhance","enjoy","ensure","enter","entertain","equip","escape",
    "establish","estimate","evaluate","examine","exceed","exchange","excite",
    "exclude","execute","exercise","exhibit","exist","expand","expect",
    "experience","experiment","explain","exploit","explore","export","expose",
    "express","extend","extract","face","facilitate","fail","fall","fancy",
    "fear","feature","feed","feel","fight","figure","file","fill","film",
    "filter","finance","find","finish","fire","fish","fit","fix","flash",
    "flee","float","flood","flow","fly","focus","fold","follow","force",
    "forget","forgive","form","found","frame","free","freeze","fuel",
    "function","fund","gain","gather","gaze","generate","get","give","glance",
    "go","govern","grab","grade","grant","grasp","greet","grip","ground",
    "grow","guarantee","guard","guess","guide","handle","hang","happen",
    "harm","hate","have","head","heal","hear","heat","help","hide","highlight",
    "hint","hire","hit","hold","honor","hook","hope","host","house","hunt",
    "hurry","hurt","identify","ignore","illustrate","imagine","impact",
    "implement","imply","import","impose","impress","improve","include",
    "incorporate","increase","indicate","influence","inform","inherit",
    "initialize","inject","innovate","input","insert","insist","inspect",
    "install","institute","instruct","insure","integrate","intend","interact",
    "interest","interpret","intervene","interview","introduce","invade",
    "invest","investigate","invite","involve","isolate","issue","join","joke",
    "judge","jump","justify","keep","kick","kill","kiss","knock","know",
    "label","lack","land","last","laugh","launch","lay","lead","lean","learn",
    "leave","lend","let","license","lie","lift","light","like","limit","line",
    "link","list","listen","live","load","loan","locate","lock","log","look",
    "lose","love","lower","maintain","make","manage","manufacture","map",
    "march","mark","market","marry","mask","master","match","matter",
    "maximize","mean","measure","meet","melt","mention","merge","mind",
    "minimize","miss","mix","model","modify","monitor","motivate","mount",
    "move","multiply","name","narrow","navigate","need","negotiate","nod",
    "nominate","note","notice","number","object","observe","obtain","occupy",
    "occur","offend","offer","open","operate","oppose","order","organize",
    "orient","outline","overcome","overlook","owe","own","pace","pack",
    "paint","park","participate","pass","paste","patch","pause","pay","peek",
    "perform","permit","persist","persuade","phrase","pick","pile","pin",
    "pitch","place","plan","plant","play","please","plot","plug","point",
    "polish","poll","pool","pop","pose","position","possess","post","pour",
    "practice","praise","pray","predict","prefer","prepare","prescribe",
    "present","preserve","press","pretend","prevent","print","prioritize",
    "probe","proceed","process","produce","profile","program","progress",
    "project","promise","promote","prompt","propose","prosecute","protect",
    "protest","prove","provide","provoke","publish","pull","pump","punish",
    "purchase","pursue","push","put","qualify","question","quit","quote",
    "race","raise","range","rank","rate","reach","react","read","realize",
    "reason","recall","receive","recognize","recommend","record","recover",
    "recruit","reduce","refer","reflect","reform","refuse","regard",
    "register","regulate","reinforce","reject","relate","relax","release",
    "rely","remain","remark","remember","remind","remove","render","renew",
    "rent","repair","repeat","replace","reply","report","represent",
    "reproduce","request","require","rescue","research","resemble","reserve",
    "resign","resist","resolve","respond","rest","restore","restrict",
    "result","retain","retire","retrieve","return","reveal","reverse",
    "review","revise","revive","reward","ride","ring","rise","risk","rob",
    "rock","roll","rotate","ruin","rule","run","rush","sacrifice","sail",
    "satisfy","save","say","scan","schedule","score","screen","script",
    "scroll","search","secure","seed","seek","seem","seize","select","sell",
    "send","sense","separate","serve","service","set","settle","shake",
    "shape","share","shed","shelter","shift","shine","ship","shock","shoot",
    "shop","shout","show","shut","sign","signal","simplify","simulate","sing",
    "sink","sit","sketch","ski","skip","sleep","slide","slip","slow","smell",
    "smile","smoke","snap","snow","solve","sort","sound","spare","speak",
    "specialize","specify","speed","spend","spin","split","sponsor","spot",
    "spread","squeeze","stabilize","staff","stage","stand","start","state",
    "stay","steal","steer","step","stick","stimulate","stop","store","storm",
    "straighten","strengthen","stress","stretch","strike","strip","struggle",
    "structure","study","stuff","stumble","submit","subscribe","succeed",
    "suffer","suggest","suit","summarize","supply","support","suppose",
    "surprise","surround","survey","survive","suspect","suspend","sustain",
    "swallow","swap","swear","sweep","swim","swing","switch","symbolize",
    "tackle","take","talk","tap","target","taste","teach","tear","tell",
    "tend","terminate","test","testify","thank","think","threaten","throw",
    "tie","time","tip","tire","title","touch","tour","trace","track","trade",
    "train","transfer","transform","translate","transmit","transport",
    "travel","treat","trick","trigger","trim","trip","trouble","trust","try",
    "tune","turn","type","undergo","understand","undertake","undo","unfold",
    "unify","unite","unlock","unpack","update","upgrade","upload","urge",
    "use","utilize","validate","value","vanish","vary","venture","verify",
    "view","violate","visit","visualize","voice","volunteer","vote","wait",
    "wake","walk","wander","want","warn","wash","waste","watch","wave",
    "wear","weigh","welcome","whisper","widen","win","wind","wish","withdraw",
    "witness","wonder","work","worry","wound","wrap","wrestle","write","yell",
    "yield","zoom",
]

# ============================================================
# NOUNS (can get: -s, -'s dropped in favor of just plural)
# ============================================================
NOUNS = [
    "ability","absence","abuse","academy","accent","accident","account",
    "achievement","acid","acre","action","activity","actor","ad","addition",
    "address","administration","administrator","adult","advance","advantage",
    "adventure","advice","affair","afternoon","age","agency","agent",
    "agreement","agriculture","aid","aim","air","aircraft","airline","airport",
    "alarm","album","alcohol","alien","alliance","ally","alternative",
    "aluminum","amateur","ambition","amendment","amount","analysis","analyst",
    "ancestor","angel","anger","angle","animal","ankle","anniversary",
    "announcement","anxiety","apartment","appeal","appearance","appetite",
    "apple","application","appointment","approach","approval","architect",
    "architecture","area","arena","argument","arm","army","arrangement",
    "array","arrow","art","article","artist","ash","aspect","assault",
    "assembly","assessment","asset","assignment","assistance","assistant",
    "associate","association","assumption","atmosphere","atom","attachment",
    "attack","attempt","attendance","attention","attitude","attorney",
    "attraction","attribute","auction","audience","aunt","author","authority",
    "automobile","autumn","avenue","average","baby","back","background",
    "backyard","bacon","bacteria","badge","bag","bail","balance","balcony",
    "ball","ballet","balloon","ballot","ban","banana","band","bank","banker",
    "bar","barn","barrel","barrier","base","baseball","basement","basin",
    "basis","basket","basketball","bat","bath","bathroom","battery","battle",
    "bay","beach","bean","bear","beard","beast","beat","beauty","bed",
    "bedroom","bee","beef","beer","behavior","being","belief","bell","belt",
    "bench","benefit","berry","bet","bias","bible","bicycle","bid","bike",
    "bill","billion","bin","bird","birth","birthday","bishop","bit","bite",
    "blade","blame","blanket","blast","blessing","blind","block","blood",
    "blow","blueprint","board","boat","body","bolt","bomb","bond","bone",
    "bonus","book","boom","boot","border","boss","bottle","bottom","boundary",
    "bow","bowl","box","boy","boyfriend","bracket","brain","branch","brand",
    "bread","break","breakfast","breast","breath","breed","brick","bride",
    "bridge","brief","brother","browser","brush","bubble","bucket","buddy",
    "budget","bug","builder","building","bulk","bullet","bunch","burden",
    "bureau","burn","bus","bush","business","butter","butterfly","button",
    "buyer","cabin","cabinet","cable","cage","cake","calcium","calendar",
    "call","calm","camera","camp","campaign","campus","can","canal",
    "candidate","candle","canvas","cap","capability","capacity","capital",
    "captain","car","carbon","card","career","cargo","carpet","carriage",
    "carrier","cart","case","cash","casino","cast","castle","cat","catalog",
    "catch","category","cathedral","cattle","cause","cave","ceiling","cell",
    "cement","census","center","ceremony","chain","chair","chairman",
    "challenge","chamber","champion","championship","chance","chancellor",
    "change","channel","chaos","chapter","character","characteristic",
    "charity","charm","chart","chase","check","cheek","cheese","chef",
    "chemical","chest","chicken","chief","child","childhood","chin","chip",
    "chocolate","choice","church","cigarette","cinema","circle",
    "circumstance","citizen","citizenship","city","civilization","claim",
    "class","classic","classroom","clause","clay","clerk","click","client",
    "cliff","climate","climb","clinic","clip","clock","clone","closet",
    "cloth","clothes","clothing","cloud","club","clue","cluster","coach",
    "coal","coalition","coast","coat","code","coffee","coin","cold",
    "collapse","collar","colleague","collection","collector","college",
    "colony","color","column","combination","comedy","comfort","command",
    "commander","comment","commerce","commission","commitment","committee",
    "commodity","communication","community","companion","company",
    "comparison","compensation","competition","competitor","complaint",
    "complement","complexity","component","composer","composition",
    "compromise","computer","concentration","concept","concern","concert",
    "conclusion","condition","conference","confidence","configuration",
    "confirmation","conflict","confusion","congress","connection",
    "consciousness","consensus","consequence","conservation","consideration",
    "conspiracy","constant","constitution","constraint","construction",
    "consultant","consumer","consumption","contact","container","content",
    "contest","context","contract","contractor","contrast","contribution",
    "controversy","convention","conversation","conviction","cookie","copy",
    "core","corner","corporation","correction","correlation","correspondent",
    "corridor","corruption","cost","cotton","couch","council","counsel",
    "count","counter","country","countryside","county","coup","couple",
    "courage","course","court","courtesy","cousin","cover","coverage","cow",
    "crack","craft","crash","cream","creation","creature","credit","crew",
    "cricket","crime","criminal","crisis","criteria","critic","criticism",
    "crop","cross","crowd","crown","crystal","cult","culture","cup",
    "cupboard","cure","curiosity","currency","curriculum","curtain","curve",
    "custody","custom","customer","cut","cycle","dad","dairy","damage",
    "dance","dancer","danger","darkness","data","database","date","daughter",
    "dawn","day","deadline","deal","dealer","dean","death","debate","debt",
    "debut","decade","deck","declaration","decline","decoration","decrease",
    "dedication","default","defeat","defense","deficit","definition",
    "degree","delay","delegation","delivery","demand","democracy","democrat",
    "demonstration","denial","density","department","departure","dependency",
    "deposit","depression","depth","deputy","description","desert","design",
    "designer","desire","desk","desktop","destination","destruction","detail",
    "detective","determination","developer","development","device",
    "deviation","devil","dialogue","diamond","diary","dictionary","diet",
    "difference","difficulty","dignity","dilemma","dimension","dinner",
    "direction","director","directory","dirt","disability","disadvantage",
    "disagreement","disaster","discipline","disclosure","discount",
    "discourse","discovery","discrimination","discussion","disease","dish",
    "disk","disorder","displacement","display","disposal","dispute",
    "disruption","distance","distinction","distribution","district",
    "diversity","division","doctor","doctrine","document","documentary",
    "dog","dollar","domain","donation","donor","door","dose","dot","doubt",
    "downtown","dozen","draft","drag","dragon","drain","drama","drawing",
    "dream","dress","drift","drill","drink","driver","drop","drought",
    "drug","drum","duck","due","dust","duty","dynamics","eagle","ear","earth",
    "earthquake","ease","east","economy","ecosystem","edge","edition",
    "editor","education","educator","effect","effectiveness","efficiency",
    "effort","egg","ego","elder","election","electricity","element",
    "elephant","elevator","elite","email","embassy","emergence","emergency",
    "emission","emotion","emperor","emphasis","empire","employee","employer",
    "employment","encounter","encouragement","end","ending","enemy","energy",
    "enforcement","engine","engineer","engineering","enterprise",
    "entertainment","enthusiasm","entity","entrance","entrepreneur","entry",
    "envelope","environment","episode","equality","equation","equipment",
    "era","error","escape","essay","essence","establishment","estate",
    "estimate","evaluation","evening","event","evidence","evil","evolution",
    "exam","examination","example","exception","exchange","excitement",
    "excuse","execution","executive","exemption","exercise","exhibit",
    "exhibition","exile","existence","exit","expansion","expectation",
    "expedition","expenditure","expense","experience","experiment","expert",
    "expertise","explanation","exploitation","exploration","explosion",
    "export","exposure","expression","extension","extent","exterior",
    "extreme","eye","fabric","face","facility","fact","factor","factory",
    "faculty","failure","faith","fall","fame","family","fan","fantasy","fare",
    "farm","farmer","fashion","fat","fate","father","fault","favor",
    "favorite","fear","feast","feature","fee","feedback","feeling","fellow",
    "fence","festival","fever","fiber","fiction","field","fighter","figure",
    "file","film","filter","final","finale","finding","finger","fire",
    "firewall","firm","fish","fitness","flag","flame","flash","flat","flavor",
    "fleet","flesh","flexibility","flight","flood","floor","flour","flow",
    "flower","fluid","fly","foam","focus","fog","fold","folk","follower",
    "food","fool","foot","footage","football","footprint","force","forecast",
    "forehead","forest","fork","form","format","formation","formula",
    "fortune","forum","forward","fossil","foundation","founder","fountain",
    "fox","fraction","fragment","frame","framework","franchise","fraud",
    "freedom","freight","frequency","friend","friendship","frog","front",
    "frontier","frost","fruit","frustration","fuel","function","fund",
    "funeral","furniture","fury","fusion","future","gadget","gain","galaxy",
    "gallery","game","gang","gap","garage","garbage","garden","garlic","gas",
    "gate","gateway","gear","gender","gene","generation","genius","genre",
    "gesture","ghost","giant","gift","girl","girlfriend","gland","glass",
    "glimpse","globe","glory","glove","goal","god","gold","golf","good",
    "goodness","government","governor","grace","grade","grain","grammar",
    "grandfather","grandmother","grandparent","grant","grape","graph","grass",
    "grave","gravity","gray","green","greeting","grief","grin","grip",
    "grocery","ground","group","grove","growth","guarantee","guard","guest",
    "guidance","guide","guideline","guilt","guitar","gun","gut","guy","gym",
    "habitat","habit","hair","half","hall","hallway","hamlet","hammer","hand",
    "handful","handle","harbor","hardship","hardware","harm","harmony","hat",
    "hatred","headline","headquarters","health","heap","hearing","heart",
    "heat","heaven","height","heir","helicopter","hell","helmet","help",
    "hemisphere","herb","heritage","hero","hierarchy","highway","hill","hint",
    "hip","historian","history","hit","hobby","hockey","hole","holiday",
    "home","homeland","homework","honor","hood","hook","hope","horizon",
    "hormone","horn","horror","horse","hospital","host","hostage","hotel",
    "hour","house","household","housing","hub","human","humor","hunger",
    "hunt","hunter","hurricane","husband","hydrogen","hypothesis","ice",
    "idea","ideal","identity","ideology","ignorance","illness","illusion",
    "illustration","image","imagination","immigrant","immigration","impact",
    "implementation","implication","import","importance","impression",
    "improvement","incentive","incident","inclusion","income","increase",
    "independence","index","indication","indicator","individual","industry",
    "inequality","infant","infection","inflation","influence","info",
    "information","infrastructure","ingredient","inhabitant","initiative",
    "injection","injury","inmate","inn","innovation","input","inquiry",
    "insect","inside","insight","inspection","inspector","inspiration",
    "installation","instance","institution","instruction","instructor",
    "instrument","insurance","integration","integrity","intelligence",
    "intensity","intention","interaction","interest","interference",
    "interior","interpretation","intervention","interview","introduction",
    "invasion","invention","inventor","inventory","investigation",
    "investigator","investment","investor","invitation","iron","island",
    "isolation","issue","item","ivory","jacket","jail","jam","jaw","jazz",
    "jealousy","jet","jewel","jewelry","job","joint","joke","journal",
    "journalist","journey","joy","judge","judgment","juice","jump","jungle",
    "jurisdiction","jury","justice","justification","keeper","kernel","key",
    "keyboard","kick","kid","kidney","killer","kind","king","kingdom","kiss",
    "kit","kitchen","knee","knife","knight","knot","knowledge","lab","label",
    "labor","laboratory","lack","ladder","lady","lake","lamp","land",
    "landscape","lane","language","lap","laptop","laser","launch","laundry",
    "lava","law","lawn","lawsuit","lawyer","layer","layout","lead","leader",
    "leadership","leaf","league","leap","leather","lecture","left","leg",
    "legacy","legend","legislation","legislature","leisure","lemon","length",
    "lens","lesson","letter","level","leverage","liability","liberal",
    "liberty","librarian","library","license","lid","lie","life","lifestyle",
    "lifetime","lift","light","lightning","likelihood","limb","lime","limit",
    "limitation","line","lineup","link","lion","lip","liquid","list",
    "listener","literacy","literature","litigation","litter","liver","living",
    "load","loan","lobby","location","lock","lodge","log","logic","logo",
    "loop","lord","loss","lot","lottery","lover","luck","luggage","lumber",
    "lunch","lung","luxury","machine","magazine","magic","magnitude","mail",
    "mainstream","maintenance","major","majority","maker","makeup","male",
    "mall","mammal","man","management","manager","mandate","manner",
    "manufacturer","manufacturing","manuscript","map","marathon","marble",
    "march","margin","mark","marker","market","marketplace","marriage","mask",
    "mass","master","match","mate","material","math","mathematics","matrix",
    "matter","maximum","mayor","meal","meaning","means","measurement","meat",
    "mechanism","medal","media","medication","medicine","medium","meeting",
    "melody","member","membership","memoir","memorial","memory","mention",
    "mentor","menu","merchant","mercy","merit","mesh","mess","message",
    "messenger","metal","metaphor","method","methodology","microphone",
    "microscope","midnight","migration","milestone","military","milk","mill",
    "million","mind","mine","mineral","minimum","minister","ministry",
    "minor","minority","minute","miracle","mirror","mismatch","missile",
    "mission","mistake","mixture","mob","mobile","mobility","mode","model",
    "moderate","modification","moment","momentum","monarch","monastery",
    "money","monitor","monkey","monopoly","monster","month","monument","mood",
    "moon","mortgage","mosque","mother","motion","motivation","motor","mount",
    "mountain","mouse","mouth","move","movement","movie","mud","murder",
    "muscle","museum","mushroom","music","musician","mystery","myth","nail",
    "name","narrative","nation","nationality","nature","navy","necessity",
    "neck","need","needle","negotiation","neighbor","neighborhood","nephew",
    "nerve","nest","net","network","neutral","news","newsletter","newspaper",
    "night","nightmare","nitrogen","nobody","nomination","nominee","noon",
    "norm","nose","note","notebook","notion","noun","novel","novelist",
    "nucleus","number","nurse","nursing","nut","nutrition","oak",
    "obligation","observation","observer","obstacle","occupation","ocean",
    "odds","offense","offering","office","officer","official","offspring",
    "oil","olive","opening","opera","operation","operator","opinion",
    "opponent","opportunity","opposition","optimism","option","orange",
    "orbit","orchestra","order","organ","organism","organization",
    "orientation","origin","outcome","outdoor","outfit","outlet","outline",
    "output","outrage","outside","outsider","oven","overhead","overlap",
    "owner","ownership","oxygen","pace","pack","package","packet","page",
    "pain","paint","painter","painting","pair","pajama","palace","palm","pan",
    "panel","panic","paper","parade","paragraph","parallel","parameter",
    "parcel","parent","parish","park","parking","parliament","part",
    "participant","participation","particle","particular","partly","partner",
    "partnership","party","passage","passenger","passion","passport","past",
    "paste","patch","patent","path","patience","patient","patriot","patrol",
    "patron","pattern","pause","payment","peace","peak","peasant","penalty",
    "pension","people","pepper","percent","percentage","perception",
    "performance","perfume","period","permission","permit","person",
    "personality","personnel","perspective","petition","petroleum",
    "phenomenon","philosopher","philosophy","phone","photo","photograph",
    "photographer","photography","phrase","physician","physics","piano",
    "picture","pie","piece","pig","pile","pillar","pilot","pin","pine",
    "pioneer","pipe","pitch","pity","pizza","place","placement","plain",
    "plan","plane","planet","planning","plant","plantation","plasma","plate",
    "platform","playground","pleasure","plenty","plot","plug","plumber",
    "pocket","poem","poet","poetry","point","poison","pole","police",
    "policeman","policy","politician","politics","poll","pollution","pond",
    "pool","pop","population","porch","port","portfolio","portion",
    "portrait","pose","position","possession","possibility","post","pot",
    "potato","potential","pottery","poultry","pound","poverty","powder",
    "power","prayer","precedent","prediction","preference","pregnancy",
    "prejudice","premier","premiere","premise","premium","preparation",
    "prescription","presence","presentation","preservation","presidency",
    "president","press","pressure","prevalence","prevention","price","pride",
    "priest","prince","princess","principal","principle","print","printer",
    "priority","prison","prisoner","privacy","privilege","prize","problem",
    "procedure","proceeding","process","processor","producer","product",
    "production","profession","professional","professor","profile","profit",
    "program","programmer","programming","progress","project","projection",
    "promise","promotion","prompt","proof","propaganda","property",
    "proportion","proposal","proposition","prosecution","prosecutor",
    "prospect","prosperity","protection","protein","protest","protocol",
    "province","provision","psychology","pub","publication","publicity",
    "publisher","pulse","pump","punch","punishment","pupil","puppet",
    "purchase","purple","purpose","pursuit","puzzle","pyramid","qualification",
    "quality","quantity","quarter","queen","query","quest","question","queue",
    "quote","rabbit","race","racism","rack","radiation","radical","radio",
    "rage","raid","rail","railroad","railway","rain","rainbow","rally","ram",
    "ranch","range","rank","rape","rat","rate","ratio","reaction","reader",
    "reading","reality","realm","rear","reason","reasoning","rebel",
    "rebellion","receipt","receiver","reception","recipe","recipient",
    "recognition","recommendation","record","recording","recovery",
    "recreation","recruit","recruitment","reduction","referee","reference",
    "referendum","reflection","reform","refuge","refugee","refusal","regime",
    "region","register","registration","regulation","rehabilitation","reign",
    "rejection","relation","relationship","relative","relief","religion",
    "reluctance","remainder","remedy","reminder","removal","rent","repair",
    "repeat","replacement","replica","reply","report","reporter",
    "representation","representative","republic","reputation","request",
    "requirement","rescue","research","researcher","reservation","reserve",
    "reservoir","residence","resident","resignation","resistance",
    "resolution","resort","resource","respect","response","responsibility",
    "rest","restaurant","restoration","restriction","result","retail",
    "retirement","retreat","return","revelation","revenue","reverse","review",
    "revolution","reward","rhetoric","rhythm","ribbon","rice","ride","rider",
    "rifle","right","ring","riot","rise","risk","ritual","rival","river",
    "road","robot","rock","rocket","rod","role","roll","romance","roof",
    "room","root","rope","rose","rotation","round","route","routine","row",
    "royalty","rugby","ruin","rule","ruler","rumor","run","rush","sacrifice",
    "sadness","safety","sail","saint","sake","salad","salary","sale",
    "salmon","salon","salt","salvation","sample","sanction","sand",
    "sandwich","satellite","satisfaction","sauce","saving","scale","scandal",
    "scenario","scene","schedule","scheme","scholar","scholarship","school",
    "science","scientist","scope","score","screen","script","sculpture",
    "sea","seal","search","season","seat","secret","secretary","sector",
    "security","seed","segment","seizure","selection","self","seller",
    "semester","senate","senator","sensation","sense","sensitivity",
    "sentence","sentiment","separation","sequence","sergeant","series",
    "servant","service","session","set","settlement","setup","shade","shadow",
    "shaft","shame","shape","share","shareholder","shark","shed","sheep",
    "sheer","sheet","shelf","shell","shelter","shield","shift","ship","shirt",
    "shock","shoe","shooting","shop","shore","shortage","shot","shoulder",
    "show","shower","shuttle","sibling","side","sidewalk","siege","sight",
    "sign","signal","signature","significance","silence","silk","silver",
    "similarity","simplicity","sin","singer","sink","sir","sister","site",
    "situation","size","skeleton","sketch","skill","skin","skull","sky",
    "slap","slave","slavery","sleep","slice","slide","slip","slope","slot",
    "smoke","snake","snack","snap","snow","soap","soccer","society","sock",
    "software","soil","soldier","solidarity","solution","son","song","sort",
    "soul","sound","soup","source","south","sovereignty","space","span",
    "spark","speaker","specialist","specialty","species","specimen",
    "spectacle","spectrum","speech","speed","spell","spending","sphere",
    "spice","spin","spine","spirit","spokesman","sponsor","sport","spot",
    "spouse","spread","spring","spy","squad","square","stability","stadium",
    "staff","stage","stake","stall","stance","standard","standing","star",
    "start","state","statement","station","statistics","statue","status",
    "statute","steam","steel","stem","step","stereotype","stick","stimulus",
    "stock","stomach","stone","stop","storage","store","storm","story",
    "stove","strain","strand","stranger","strategy","straw","streak",
    "stream","street","strength","stress","stretch","strike","string","strip",
    "stroke","structure","struggle","student","studio","study","stuff",
    "style","subject","submission","subscriber","subscription","substance",
    "substitute","suburb","success","successor","sugar","suggestion","suit",
    "suite","sum","summary","summer","summit","sun","sunrise","sunset",
    "supermarket","supplier","supply","support","supporter","surface",
    "surgeon","surgery","surplus","surprise","surrender","surrounding",
    "surveillance","survey","survival","survivor","suspect","suspension",
    "suspicion","swamp","swap","sweat","sweep","swimming","switch","sword",
    "symbol","sympathy","symptom","syndrome","syntax","system","tab","table",
    "tablet","tactic","tail","tale","talent","talk","tank","tap","tape",
    "target","tariff","task","taste","tax","taxi","taxpayer","tea","teacher",
    "teaching","team","tear","technique","technology","teenager","telephone",
    "telescope","television","temperature","temple","tenant","tendency",
    "tender","tennis","tension","tent","tenure","term","terminal","terrain",
    "territory","terror","terrorism","terrorist","test","testament",
    "testimony","testing","text","textbook","textile","texture","thanks",
    "theater","theft","theme","therapy","thesis","thickness","thief","thing",
    "thinking","thought","thread","threat","threshold","throat","throne",
    "thrust","thumb","ticket","tide","tie","timber","time","timeline",
    "timing","tin","tip","tissue","title","tobacco","toe","tolerance",
    "toll","tomato","tomorrow","tone","tongue","tool","tooth","top","topic",
    "torture","total","touch","tour","tourism","tourist","tournament","tower",
    "town","toy","trace","track","trade","trader","tradition","traffic",
    "tragedy","trail","trailer","train","trainer","training","trait",
    "transaction","transcript","transfer","transformation","transition",
    "translation","transmission","transparency","transport","transportation",
    "trap","trash","trauma","travel","traveler","tray","treasure","treasury",
    "treaty","tree","trend","trial","tribe","tribute","trick","trigger",
    "trillion","trio","triumph","troop","trophy","trouble","trousers",
    "truck","trunk","trust","truth","tube","tumor","tune","tunnel","turkey",
    "turn","tutor","twist","type","uncle","understanding","unemployment",
    "uniform","union","unit","unity","universe","university","update",
    "upgrade","usage","user","utility","vacation","vaccine","valley","value",
    "van","variable","variation","variety","vehicle","vendor","venture",
    "venue","verb","verdict","version","vessel","veteran","victim","victory",
    "video","view","viewer","village","villain","violation","violence",
    "virtue","virus","visa","visibility","vision","visit","visitor","visual",
    "vitamin","vocabulary","voice","volume","volunteer","vote","voter",
    "vulnerability","wage","waist","wait","wake","walk","wall","wallet",
    "wander","war","ward","warehouse","warfare","warmth","warning","warrant",
    "warrior","waste","watch","water","wave","way","weakness","wealth",
    "weapon","weather","web","website","wedding","weed","week","weekend",
    "welfare","well","west","whale","wheat","wheel","white","whole","width",
    "wife","wilderness","wildlife","will","wind","window","wine","wing",
    "winner","winter","wire","wisdom","wish","withdrawal","witness","wolf",
    "woman","wood","wool","word","work","worker","workforce","workshop",
    "world","worm","worry","worship","worth","wound","wrapper","wrist",
    "writer","writing","yard","yarn","year","yield","yoga","youth","zone",
]

# ============================================================
# ADJECTIVES (can get: -ly, -ness, -er, -est, un-)
# ============================================================
ADJECTIVES = [
    "able","absent","absolute","abstract","abundant","academic","acceptable",
    "accessible","accurate","active","actual","acute","additional","adequate",
    "adjacent","administrative","adorable","adult","advanced","adverse",
    "affordable","afraid","aggressive","alive","alleged","alone","alternative",
    "amazing","ambitious","ample","ancient","angry","annual","anonymous",
    "anxious","apparent","applicable","appropriate","arbitrary","artificial",
    "artistic","attractive","authentic","automatic","available","average",
    "aware","awful","awkward","bad","bare","basic","beautiful","big","bitter",
    "bizarre","blank","blind","bloody","bold","boring","brave","brief",
    "bright","brilliant","broad","broken","brown","brutal","busy","calm",
    "capable","careful","casual","cautious","central","certain","cheap",
    "chief","chronic","civil","civilian","classic","clean","clear","clever",
    "clinical","close","closed","coastal","cognitive","cold","collective",
    "colonial","colorful","comfortable","commercial","common","communist",
    "compact","comparable","compatible","compelling","competitive","complete",
    "complex","comprehensive","compulsory","concrete","confident",
    "confidential","confused","conscious","conservative","considerable",
    "consistent","constant","constitutional","contemporary","content",
    "continental","conventional","cool","cooperative","core","corporate",
    "correct","corresponding","costly","countless","creative","criminal",
    "critical","crude","cruel","cultural","curious","current","custom",
    "cute","daily","dangerous","dark","dead","deaf","dear","decent","deep",
    "defensive","definite","deliberate","delicate","democratic","dense",
    "dependent","depressed","descriptive","desperate","detailed","developing",
    "devoted","different","difficult","digital","diplomatic","direct","dirty",
    "disabled","disappointed","distant","distinct","distinctive","diverse",
    "divine","dominant","double","dramatic","drunk","dry","dual","due",
    "dull","dumb","dynamic","eager","early","eastern","easy","economic",
    "educational","effective","efficient","elaborate","elderly","electoral",
    "electric","electronic","elegant","eligible","emotional","empirical",
    "empty","endless","enormous","entire","environmental","equal","essential",
    "eternal","ethical","ethnic","evident","evil","exact","excellent",
    "exceptional","excessive","exclusive","executive","exempt","existing",
    "exotic","expensive","experienced","experimental","explicit","explosive",
    "extensive","external","extra","extraordinary","extreme","faint","fair",
    "faithful","false","familiar","famous","fancy","fantastic","far",
    "fascinating","fashionable","fast","fat","fatal","favorable","favorite",
    "federal","fellow","female","feminine","fierce","final","financial",
    "fine","firm","fiscal","fit","fixed","flat","flexible","floating",
    "fluent","fond","foolish","foreign","formal","former","forward",
    "fossil","fragile","free","frequent","fresh","friendly","front","frozen",
    "full","fun","functional","fundamental","funny","furious","future",
    "gay","general","generic","generous","genetic","gentle","genuine",
    "giant","glad","global","golden","good","gorgeous","governmental","grim",
    "gross","guilty","handsome","handy","happy","hard","harmful","harsh",
    "healthy","heavy","helpful","hidden","high","historic","historical",
    "hollow","holy","homeless","honest","horrible","hostile","hot","household",
    "huge","human","humble","hungry","ideal","identical","ill","illegal",
    "imaginary","immediate","immense","immune","imperial","implicit",
    "important","impossible","impressive","inadequate","inappropriate",
    "incident","incomplete","incredible","independent","indirect",
    "individual","industrial","inevitable","inferior","infinite","informal",
    "inherent","initial","inland","inner","innocent","innovative",
    "insufficient","intact","integral","intellectual","intelligent",
    "intense","intensive","interactive","interested","interesting","interim",
    "interior","intermediate","internal","international","intimate",
    "invalid","invisible","involved","isolated","joint","junior","just",
    "keen","key","kind","known","large","late","lateral","latter","lazy",
    "lean","left","legal","legendary","legislative","legitimate","lengthy",
    "lesser","liable","liberal","light","likely","limited","linear","liquid",
    "literary","little","live","lively","living","local","logical","lone",
    "lonely","long","loose","lost","loud","low","lower","loyal","lucky",
    "mad","magic","magnetic","magnificent","main","mainstream","major",
    "male","managing","mandatory","manual","marine","married","marvelous",
    "massive","mature","maximum","meaningful","mechanical","medical","mental",
    "mere","metropolitan","middle","mild","military","minimal","minimum",
    "minor","misleading","missing","mixed","mobile","moderate","modern",
    "modest","molecular","monetary","monthly","moral","multiple","municipal",
    "mutual","mysterious","naked","narrow","nasty","national","native",
    "natural","naval","near","nearby","neat","necessary","negative","neither",
    "nervous","net","neutral","new","next","nice","noble","nominal","normal",
    "northern","notable","novel","nuclear","numerous","objective",
    "occasional","occupational","odd","offensive","official","ongoing",
    "online","open","operational","opposite","optional","orange","ordinary",
    "organic","organizational","original","orthodox","other","outdoor",
    "outer","outside","outstanding","overall","overseas","overwhelming",
    "own","painful","pale","parallel","parental","partial","particular",
    "passive","past","patient","patriotic","peaceful","peculiar","permanent",
    "persistent","personal","philosophical","physical","pink","plain",
    "plastic","pleasant","pleased","plentiful","plus","pointed","polar",
    "polite","political","poor","popular","portable","positive","possible",
    "postal","potential","powerful","practical","precious","precise",
    "predictable","predominant","pregnant","preliminary","premier","premium",
    "prepared","present","presidential","previous","primary","prime",
    "primitive","principal","prior","private","probable","productive",
    "professional","profitable","profound","progressive","prominent",
    "prompt","proper","proportional","proposed","prospective","protective",
    "provincial","psychological","public","pure","purple","qualified",
    "quiet","racial","radical","random","rapid","rare","rational","raw",
    "ready","real","realistic","reasonable","recent","red","regional",
    "regular","regulatory","related","relative","relevant","reliable",
    "religious","reluctant","remaining","remarkable","remote","renewable",
    "repeated","representative","residential","respective","responsible",
    "restrictive","retail","reverse","revolutionary","rich","rigid","rival",
    "robust","romantic","rough","round","routine","royal","rude","ruling",
    "rural","sacred","sad","safe","satisfactory","scared","scattered",
    "scientific","secondary","secret","secular","secure","selective",
    "senior","sensitive","separate","serious","severe","shallow","sharp",
    "sheer","short","shy","sick","significant","silent","silly","similar",
    "simple","single","skilled","slim","slight","slow","small","smart",
    "smooth","sober","social","socialist","soft","solar","sole","solid",
    "solo","sophisticated","sorry","sound","south","southern","sovereign",
    "spare","spatial","special","specific","spectacular","spiritual","stable",
    "standard","static","statistical","steady","steep","stiff","still",
    "straight","strange","strategic","strict","striking","strong",
    "structural","stupid","subject","subsequent","substantial","subtle",
    "successful","successive","sudden","sufficient","suitable","sunny",
    "super","superb","superior","supplementary","supportive","supposed",
    "supreme","sure","surgical","surplus","surprising","suspicious",
    "sustainable","sweet","swift","symbolic","sympathetic","systematic",
    "tactical","talented","tall","technical","temporary","tender",
    "territorial","therapeutic","thick","thin","thorough","tight","tiny",
    "tired","top","total","tough","toxic","traditional","tragic",
    "transparent","tremendous","tribal","tropical","troubled","true",
    "typical","ugly","ultimate","unable","uncertain","underground",
    "underlying","unemployed","unexpected","unfortunate","unhappy","uniform",
    "unique","universal","unknown","unlikely","unnecessary","unprecedented",
    "unusual","upper","upset","urban","urgent","useful","usual","vacant",
    "vague","valid","valuable","variable","varied","various","vast",
    "verbal","vertical","viable","violent","virtual","visible","visual",
    "vital","vivid","vocal","voluntary","vulnerable","warm","weak","wealthy",
    "weird","welcome","well","western","wet","white","whole","wicked","wide",
    "wild","willing","wise","wonderful","wooden","working","worldwide",
    "worried","worse","worst","worthy","wrong","young",
]

# ============================================================
# EXTRA WORDS (adverbs, prepositions, conjunctions, pronouns, etc.)
# ============================================================
EXTRAS = [
    "i","me","my","myself","we","our","ours","ourselves","you","your",
    "yours","yourself","yourselves","he","him","his","himself","she","her",
    "hers","herself","it","its","itself","they","them","their","theirs",
    "themselves","what","which","who","whom","this","that","these","those",
    "am","is","are","was","were","be","been","being","has","had","having",
    "does","did","doing","will","would","shall","should","may","might",
    "can","could","must","ought","need","dare","here","there","when","where",
    "why","how","all","each","every","both","few","more","most","other",
    "some","such","no","nor","not","only","own","same","so","than","too",
    "very","just","also","still","even","already","always","never","often",
    "sometimes","usually","perhaps","maybe","probably","certainly",
    "definitely","obviously","clearly","simply","basically","essentially",
    "literally","actually","apparently","presumably","roughly","ultimately",
    "virtually","accordingly","additionally","alternatively","consequently",
    "furthermore","hence","however","indeed","meanwhile","moreover",
    "nevertheless","nonetheless","otherwise","regardless","similarly",
    "subsequently","therefore","thus","about","above","across","after",
    "against","along","among","around","at","before","behind","below",
    "beneath","beside","besides","between","beyond","by","despite","down",
    "during","except","for","from","in","inside","into","near","of","off",
    "on","onto","out","outside","over","past","per","plus","round","since",
    "through","throughout","to","toward","towards","under","underneath",
    "unlike","until","up","upon","via","with","within","without","and","but",
    "or","yet","so","because","although","though","while","whereas",
    "whenever","wherever","whether","if","unless","since","once","as",
    "than","that","then","now","today","tomorrow","yesterday","ago","soon",
    "later","earlier","anyway","anyhow","anywhere","everywhere","nowhere",
    "somewhere","somehow","somewhat","enough","quite","rather","pretty",
    "fairly","slightly","hardly","barely","scarcely","merely","nearly",
    "almost","altogether","entirely","exactly","extremely","greatly",
    "highly","increasingly","largely","mainly","mostly","particularly",
    "partly","primarily","significantly","slightly","somewhat","strongly",
    "substantially","truly","widely",
]

# ============================================================
# DERIVATION FUNCTIONS (conservative, real-word-like)
# ============================================================

def derive_verb(word):
    """Generate common verb forms."""
    forms = {word}
    # -s (third person)
    if word.endswith(("s","sh","ch","x","z")):
        forms.add(word + "es")
    elif word.endswith("y") and len(word) > 1 and word[-2] not in "aeiou":
        forms.add(word[:-1] + "ies")
    else:
        forms.add(word + "s")

    # -ed (past tense)
    if word.endswith("e"):
        forms.add(word + "d")
    elif word.endswith("y") and len(word) > 1 and word[-2] not in "aeiou":
        forms.add(word[:-1] + "ied")
    else:
        forms.add(word + "ed")

    # -ing (gerund)
    if word.endswith("e") and not word.endswith("ee"):
        forms.add(word[:-1] + "ing")
    else:
        forms.add(word + "ing")

    # -er (doer)
    if word.endswith("e"):
        forms.add(word + "r")
    else:
        forms.add(word + "er")

    # -tion / -ment (nominalization) only for selected endings
    if word.endswith("ate"):
        forms.add(word[:-1] + "ion")
        forms.add(word[:-1] + "ions")
    if word.endswith("ify"):
        forms.add(word[:-1] + "cation")
        forms.add(word[:-1] + "cations")

    return forms


def derive_noun(word):
    """Generate plural forms of nouns."""
    forms = {word}
    if word.endswith(("s","sh","ch","x","z")):
        forms.add(word + "es")
    elif word.endswith("y") and len(word) > 1 and word[-2] not in "aeiou":
        forms.add(word[:-1] + "ies")
    elif word.endswith("f"):
        forms.add(word[:-1] + "ves")
        forms.add(word + "s")
    elif word.endswith("fe"):
        forms.add(word[:-2] + "ves")
        forms.add(word + "s")
    else:
        forms.add(word + "s")
    return forms


def derive_adjective(word):
    """Generate adverb (-ly) and noun (-ness) forms, plus comparatives."""
    forms = {word}

    # -ly (adverb)
    if word.endswith("y") and len(word) > 2:
        forms.add(word[:-1] + "ily")
    elif word.endswith("le"):
        forms.add(word[:-1] + "y")
    elif word.endswith("ic"):
        forms.add(word + "ally")
    else:
        forms.add(word + "ly")

    # -ness (noun form)
    if word.endswith("y") and len(word) > 2:
        forms.add(word[:-1] + "iness")
    else:
        forms.add(word + "ness")

    # -er, -est (comparative, superlative) only for short adjectives
    if len(word) <= 6 and not word.endswith(("al","ful","ous","ive","ed")):
        if word.endswith("e"):
            forms.add(word + "r")
            forms.add(word + "st")
        elif word.endswith("y") and len(word) > 2:
            forms.add(word[:-1] + "ier")
            forms.add(word[:-1] + "iest")
        else:
            forms.add(word + "er")
            forms.add(word + "est")

    # un- prefix
    forms.add("un" + word)

    return forms


def main():
    output_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "..", "data", "dictionary.txt"
    )

    all_words = set()

    # Process verbs
    for word in VERBS:
        w = word.strip().lower()
        if w and w.isalpha():
            for form in derive_verb(w):
                if form.isalpha() and len(form) >= 2:
                    all_words.add(form)

    # Process nouns
    for word in NOUNS:
        w = word.strip().lower()
        if w and w.isalpha():
            for form in derive_noun(w):
                if form.isalpha() and len(form) >= 2:
                    all_words.add(form)

    # Process adjectives
    for word in ADJECTIVES:
        w = word.strip().lower()
        if w and w.isalpha():
            for form in derive_adjective(w):
                if form.isalpha() and len(form) >= 2:
                    all_words.add(form)

    # Add extras as-is
    for word in EXTRAS:
        w = word.strip().lower()
        if w and w.isalpha() and len(w) >= 1:
            all_words.add(w)

    # Sort and write
    sorted_words = sorted(all_words)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        for word in sorted_words:
            f.write(word + "\n")

    print(f"Dictionary generated: {len(sorted_words)} words")
    print(f"Saved to: {output_path}")


if __name__ == "__main__":
    main()
