# Regenerates decks/memory-verses-anki.txt. Run from the repo root: python3 tools/memory-verses.py
# Keep each verse key the same when editing, so review history carries over.
# Source of decks/memory-verses-anki.txt. NIV text as printed in "Memory Verse Test" (Brighton Youth, 19 Dec 2026).
verses = [
 ("Begin 1","1jn-5-11","1 John 5:11–12",["And this is the testimony:","God has given us eternal life,","and this life is in his Son.","Whoever has the Son has life;","whoever does not have the Son of God","does not have life."]),
 ("Begin 1","gal-2-20","Galatians 2:20",["I have been crucified with Christ","and I no longer live,","but Christ lives in me.","The life I now live in the body,","I live by faith in the Son of God,","who loved me","and gave himself for me."]),
 ("Begin 1","jn-15-7","John 15:7",["If you remain in me","and my words remain in you,","ask whatever you wish,","and it will be done for you."]),
 ("Begin 1","heb-10-24","Hebrews 10:24–25",["And let us consider","how we may spur one another on","towards love and good deeds,","not giving up meeting together,","as some are in the habit of doing,","but encouraging one another –","and all the more","as you see the Day approaching."]),
 ("Begin 1","rom-12-1","Romans 12:1",["Therefore, I urge you, brothers and sisters,","in view of God’s mercy,","to offer your bodies as a living sacrifice,","holy and pleasing to God –","this is your true and proper worship."]),
 ("Begin 1","rom-1-16","Romans 1:16",["For I am not ashamed of the gospel,","because it is the power of God","that brings salvation to everyone who believes:","first to the Jew,","then to the Gentile."]),
 ("Begin 2","heb-11-6","Hebrews 11:6",["And without faith","it is impossible to please God,","because anyone who comes to him","must believe that he exists","and that he rewards those","who earnestly seek him."]),
 ("Become","1tim-1-17","1 Timothy 1:17",["Now to the King eternal,","immortal, invisible,","the only God,","be honour and glory","for ever and ever.","Amen."]),
 ("Become","2cor-5-21","2 Corinthians 5:21",["God made him who had no sin","to be sin for us,","so that in him","we might become the righteousness of God."]),
 ("Become","2tim-3-16","2 Timothy 3:16–17",["All Scripture is God-breathed","and is useful for teaching,","rebuking, correcting","and training in righteousness,","so that the servant of God","may be thoroughly equipped","for every good work."]),
]
rows=[]
for sec,key,ref,parts in verses:
    deck=f"Memory Verses::{sec}"; full=" ".join(parts); st=sec.lower().replace(" ","-")
    cloze=" ".join(f"{{{{c{i}::{p}}}}}" for i,p in enumerate(parts,1))
    rows.append([f"mv-{key}-phrases","Cloze",deck,f"<b>{ref}</b><br>{cloze}",f"<small>{ref} (NIV)</small>",f"memory-verse {st} {key} phrase"])
    rows.append([f"mv-{key}-recite","Basic",deck,f"Recite <b>{ref}</b>",f"{full}<br><small>{ref} (NIV)</small>",f"memory-verse {st} {key} recite"])
    rows.append([f"mv-{key}-ref","Basic",deck,f"Which verse? “{parts[0]} …”",f"<b>{ref}</b><br>{full}<br><small>NIV</small>",f"memory-verse {st} {key} reference"])

# Psalm 1 (NIV): one note set per verse, lines kept as poetry, plus a whole-psalm recite card.
psalm1 = [
 (1,["Blessed is the one","who does not walk in step with the wicked","or stand in the way that sinners take","or sit in the company of mockers,"]),
 (2,["but whose delight is in the law of the LORD,","and who meditates on his law day and night."]),
 (3,["That person is like a tree planted by streams of water,","which yields its fruit in season","and whose leaf does not wither—","whatever they do prospers."]),
 (4,["Not so the wicked!","They are like chaff","that the wind blows away."]),
 (5,["Therefore the wicked will not stand in the judgment,","nor sinners in the assembly of the righteous."]),
 (6,["For the LORD watches over the way of the righteous,","but the way of the wicked leads to destruction."]),
]
deck="Memory Verses::Psalm 1"
for n,parts in psalm1:
    key=f"ps-1-{n}"; ref=f"Psalm 1:{n}"; full="<br>".join(parts)
    cloze="<br>".join(f"{{{{c{i}::{q}}}}}" for i,q in enumerate(parts,1))
    rows.append([f"mv-{key}-phrases","Cloze",deck,f"<b>{ref}</b><br>{cloze}",f"<small>{ref} (NIV)</small>",f"memory-verse psalm-1 {key} phrase"])
    rows.append([f"mv-{key}-recite","Basic",deck,f"Recite <b>{ref}</b>",f"{full}<br><small>{ref} (NIV)</small>",f"memory-verse psalm-1 {key} recite"])
    rows.append([f"mv-{key}-ref","Basic",deck,f"Which verse? “{parts[0]} …”",f"<b>{ref}</b><br>{full}<br><small>NIV</small>",f"memory-verse psalm-1 {key} reference"])
whole="<br><br>".join(f"<b>{n}</b> "+"<br>".join(parts) for n,parts in psalm1)
rows.append(["mv-ps-1-whole","Basic",deck,"Recite all of <b>Psalm 1</b> (verses 1–6)",f"{whole}<br><small>Psalm 1 (NIV)</small>","memory-verse psalm-1 recite"])
hdr="#separator:tab\n#html:true\n#guid column:1\n#notetype column:2\n#deck column:3\n#tags column:6\n"
open("decks/memory-verses-anki.txt","w").write(hdr+"\n".join("\t".join(r) for r in rows)+"\n")
print(len(rows),"notes,", sum(len(v[3]) for v in verses)+2*len(verses)+sum(len(q) for _,q in psalm1)+2*len(psalm1)+1,"cards")
for sec,key,ref,parts in verses: print(f"{ref}: {' '.join(parts)}")
