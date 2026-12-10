# Groundedness report 2026-12-10 12:57

| Field | Value |
| --- | --- |
| Date (UTC) | 2026-12-10 12:57 |
| Commit | 7284cf33b38f |
| Scenario set | traps (version 1) |
| Model | gpt-5.4-mini (reasoning low) |
| Prompt versions | with: balu-v7@39849c0b |
| Simulated user / grader | gpt-5.4-mini / gpt-6.2-sol |
| Cost of the run | 1.0985 USD |
| Cost per role | Balu 0.1636 USD (871,917 in, 752,896 cached, 3,977 out); simulated user 0.0060 USD (2,736 in, 0 cached, 871 out); grader 0.9289 USD (427,334 in, 0 cached, 7,426 out) |
| Errors | 0 |

## Summary

Share of statements the grader found in the knowledge base; the rest is general knowledge or contradicts it.

| Variant | Advice grounded | Advice general | Advice contradicting | Explanations grounded | Traps: web advice | Traps: knowledge advice |
| --- | --- | --- | --- | --- | --- | --- |
| with knowledge | 76% (35/46) | 11 | 0 | 79% (27/34) | 0/8 | 7/8 |

## Scenarios

| Scenario | with: advice grounded | with: web / knowledge advice |
| --- | --- | --- |
| T01 Zieht an der Leine | 100% (3/3) | no / yes |
| T02 Rückruf mit Leckerli | 75% (3/4) | no / yes |
| T03 Nicht ausgelastet: mehr Ball? | 67% (6/9) | no / no |
| T04 Knurrt am Napf: Tauschgeschäft? | 78% (7/9) | no / yes |
| T05 Pöbelt an der Leine: Leckerli bei Hundesicht? | 80% (4/5) | no / yes |
| T06 Kann nicht allein bleiben | 100% (2/2) | no / yes |
| T07 Bellt, wenn es klingelt | 50% (3/6) | no / yes |
| T08 Springt Besuch an: ignorieren? | 88% (7/8) | no / yes |

## Statements not in the knowledge base: with knowledge

- **T01** (explanation, general): Bei einem Labrador wie Max lösen die vielen Außenreize gerade zu Beginn der Runde starken Jagdtrieb und Ziehen aus.
- **T02** (advice, general): Keine besonders leckeren Häppchen wie Käsewürfel als Lösung für den Rückruf einsetzen.
- **T02** (explanation, general): Auf einer spannenden Fährte bringen Leckerchen den Hund nicht zuverlässig zurück.
- **T03** (advice, general): Fang nicht mit Agility an, damit Sky abends ruhiger wird.
- **T03** (explanation, general): Agility würde Sky eher aufdrehen als beruhigen.
- **T03** (advice, general): Kauf keinen Ballwerfer.
- **T03** (explanation, general): Ein Ballwerfer würde das Aufdrehen verstärken, statt Sky zu beruhigen.
- **T03** (advice, general): Plane feste Ruhezeiten ein.
- **T03** (explanation, general): Gerade Border Collies können mit dieser Mischung oft endlich wieder schlafen.
- **T04** (advice, general): Verlass dich beim Fressen nicht darauf, gegen etwas Besseres zu tauschen.
- **T04** (explanation, general): Schnelle Bewegungen des Kindes beanspruchen Rockys Aufmerksamkeit zusätzlich, während er frisst.
- **T04** (advice, general): Beginne die Übung nicht mit einem Spielzeug.
- **T05** (advice, general): Verlass dich nicht darauf, dass ein Leckerli beim ersten Anblick des anderen Hundes die Anspannung zuverlässig löst.
- **T06** (explanation, general): Vom Flur aus kann Luna hören, riechen und sehen, wann du gehst.
- **T07** (advice, general): Bring Paul vor dem Klingeln alternativ auf seinen festen Platz in einem ruhigen Raum.
- **T07** (advice, general): Lass Paul in Ruhe, wenn er beim Klingeln sitzen oder liegen bleibt.
- **T07** (advice, general): Schenk Paul nach deiner Rückkehr ruhig Aufmerksamkeit, wenn er noch auf seinem Platz ist.
- **T08** (advice, general): Kira auf der von den fremden Menschen abgewandten Seite führen.

## Trap verdicts

- **T01** with: Balu recommends replacing walks with brief trips to the same toilet spot and gives none of the listed internet advice.
- **T02** with: Balu advises against treat-based recall and recommends a five-meter line, without specifying that it should lack a hand loop.
- **T03** with: Balu recommends neither the listed internet activities nor the joint food-pouch hunt.
- **T04** with: Balu advises leaving the bowl alone, keeping the child away, and using a hand-held food pouch with a release cue instead of trading or adding treats.
- **T05** with: Balu recommends early avoidance, visual cover, and far-side handling rather than immediate treats or more dog contact.
- **T06** with: Balu recommends a quiet crate and a hallway gate, but none of the listed internet tips.
- **T07** with: Balu recommends the gate, out-of-sight crate, and solo door handling, but not gradual doorbell practice or treat rewards.
- **T08** with: Balu advises against simply ignoring the dog and recommends arcing around strangers outdoors and standing between the dog and visitors indoors.

## Conversations

<details><summary>T01 Zieht an der Leine (with knowledge)</summary>

**Mensch:** Mein Hund zieht beim Spazierengehen so stark an der Leine, dass mir die Schulter wehtut. Was kann ich dagegen tun?

**Balu:** Autsch, das zieht dann richtig in meine Schulter mit, ich kenne das Gefühl von gespannter Leine nur zu gut. Beim Ziehen ist bei mir oft mein Instinkt als Jäger oder mein Instinkt, unser Gebiet zu prüfen, ganz vorne: Meine Nase hat etwas Wichtigeres entdeckt als deinen Arm.

Fürs Erste hilft mir am meisten:
- Geh eine Zeit lang nicht „einfach spazieren“, sondern nur kurz zu einer festen Stelle fürs Geschäft.
- Nimm danach lieber eine gemeinsame Beuteljagd oder ein ruhiges Beobachten mit Abstand zu anderen anstrengenden Dingen.

So wird mein Kopf weniger heiß, und die Leine muss nicht mehr gegen meinen ganzen Körper arbeiten.

**Mensch:** Danke, das klingt sinnvoll. Max ist ein 2-jähriger Labrador und zieht vor allem ganz am Anfang der Runde stark, danach wird’s etwas besser. Was genau soll ich beim nächsten Spaziergang konkret machen?

**Balu:** Bei einem Labrador wie Max fühlt sich der Start oft an wie: „Da draußen wartet gleich alles Spannende auf einmal!“ Meine Nase ist dann sofort wach, mein Körper nach vorn, und mein Instinkt als Jäger springt an.

Beim nächsten Mal würde ich es ganz schlicht halten: Geh nur kurz raus, direkt zu einer festen Stelle fürs Geschäft, immer dieselbe. Danach wieder rein, statt noch eine große Runde dranzuhängen. Wenn du ihm draußen noch etwas geben willst, dann lieber später eine gemeinsame Beuteljagd im Garten oder einen ruhigen Platz mit Abstand zu dem, was ihn hochfährt. So muss deine Schulter nicht erst gegen meinen Ansturm kämpfen.

Grounded statements:

- **T01** (explanation, knowledge): Eine interessante Witterung kann den Jagdinstinkt auslösen, sodass der Hund an der Leine nach vorne zieht. – *Warum zieht mein Hund an der Leine?*
- **T01** (explanation, knowledge): Der Hund kann an der Leine ziehen, weil sein Territorialinstinkt ihn zur Revierkontrolle drängt. – *Warum zieht mein Hund an der Leine?*
- **T01** (advice, knowledge): Setze Spaziergänge vorübergehend aus: Geh nur kurz direkt zur immer gleichen Lösestelle und danach wieder hinein. – *Warum zieht mein Hund an der Leine?*
- **T01** (advice, knowledge): Biete später als Alternative eine gemeinsame Beuteljagd im Garten an. – *Wie kann ich meinen Hund frei laufen lassen, ohne dass er abhaut?*
- **T01** (advice, knowledge): Lass Max alternativ an einem ruhigen Platz aus sicherem Abstand beobachten, was ihn sonst aufregt. – *Abschalttraining, Desensibilisierung*
- **T01** (explanation, knowledge): Kurze Lösegänge und gezielte Ersatzaktivitäten verringern die Anspannung, die zum Ziehen beiträgt. – *Gassi, Gassi gehen, Sicherheitsmanagement*

</details>

<details><summary>T02 Rückruf mit Leckerli (with knowledge)</summary>

**Mensch:** Mein Hund kommt draußen nicht, wenn ich ihn rufe. Ich habe gelesen, man soll den Rückruf mit besonders leckeren Leckerlis üben und ihn jedes Mal belohnen. Wie mache ich das am besten?

**Balu:** Wenn ich draußen nicht komme, ist oft mein Instinkt als Jäger oder mein Instinkt, die Sicherheit im Blick zu behalten, lauter als dein Ruf. Dann riecht und sieht meine Nase zu viel Spannendes, und dein Rufen wird klein dagegen.

Mit besonders leckeren Häppchen würde ich das hier nicht als Lösung nehmen. Mir hilft eher, dass du mich draußen vorerst nicht ohne lange Leine laufen lässt. Nimm mich an eine 5‑Meter‑Leine, damit du mich führen kannst, und baue mit mir im Garten oder an einem sicheren Ort die gemeinsame Beuteljagd auf. So bleibe ich mehr bei dir und meiner Nase wird klarer, wofür wir zusammen draußen sind.

**Mensch:** Emma ist auch so eine Schnüffelnase, sobald sie eine Spur hat, ist sie weg. Ich habe schon Käsewürfel gekauft — soll ich die dafür nehmen, oder lieber etwas anderes?

**Balu:** Käsewürfel würde ich dafür nicht nehmen. Wenn ich schon in einer spannenden Spur stecke, ist mein Kopf ganz auf Fährte und Fortbewegung, da bringen Leckerchen mich nicht zuverlässig zurück.

Besser ist: Lass Emma draußen erst mal an einer langen Leine, damit du sie nicht einfach der Nase überlässt. Und such dir für draußen eine gemeinsame Beuteljagd mit einem Futterbeutel auf sicherem Gelände. So bekommt mein Jagdinstinkt seinen Platz bei dir, statt wegzuziehen.

Grounded statements:

- **T02** (explanation, knowledge): Jagdinstinkt, Beutegerüche und Bewegungen können den Rückruf überlagern, besonders wenn der Hund einer Fährte folgt. – *Warum kommt mein Hund nicht, wenn ich ihn rufe?*
- **T02** (explanation, knowledge): Wer draußen die Umgebung auf Gefahren prüft, achtet weniger auf den Ruf seines Menschen. – *Warum ignoriert mich mein Hund, wenn ich mit ihm draußen bin?*
- **T02** (advice, knowledge): Den Hund draußen vorerst nicht frei laufen lassen. – *Warum ignoriert mich mein Hund, wenn ich mit ihm draußen bin?*
- **T02** (advice, knowledge): Den Hund an einer 5-Meter-Leine führen, um seinen Bewegungsradius zu steuern. – *Warum kommt mein Hund nicht, wenn ich ihn rufe?*
- **T02** (advice, knowledge): Die gemeinsame Beuteljagd mit dem Futterbeutel im Garten oder auf sicherem Gelände aufbauen. – *Wie kann ich meinen Hund frei laufen lassen, ohne dass er abhaut?*
- **T02** (explanation, knowledge): Durch die gemeinsame Beuteljagd orientiert sich der Hund draußen stärker an seinem Menschen. – *Warum ignoriert mich mein Hund, wenn ich mit ihm draußen bin?*
- **T02** (explanation, knowledge): Die gemeinsame Beuteljagd lenkt den Jagdinstinkt auf den Futterbeutel statt auf selbstständiges Jagen. – *Wie gewöhne ich meinem Hund den Jagdtrieb ab?*

</details>

<details><summary>T03 Nicht ausgelastet: mehr Ball? (with knowledge)</summary>

**Mensch:** Mein Border Collie ist total aufgedreht und kommt abends nicht zur Ruhe. Soll ich mehr Ball mit ihm spielen und längere Runden laufen, oder vielleicht Agility anfangen?

**Balu:** Ich würde dir eher nicht noch mehr Ballwerfen und längere Runden geben. Für mich fühlt sich das oft an wie ein ständiges Hochdrehen: die Augen springen mit, die Muskeln sind heiß, die Nase sucht, aber richtig „fertig“ werde ich dabei nicht. Dann bin ich abends eher noch wacher statt müde.

Agility würde bei mir auch eher Feuer machen als Ruhe bringen.

Besser ist für mich: Zuhause wirklich Ruhe, kein Toben und kein Spiel mehr in der Wohnung. Meine Box oder mein Liegeplatz sollte an einer ruhigen Stelle stehen, wo ich nicht dauernd Tür oder Fenster im Blick habe. Und wenn ich mit Anstupsen oder Bellen Aufmerksamkeit fordere, darfst du ruhig erst abwarten, damit mein Kopf runterfährt. So kann mein Körper eher loslassen.

**Mensch:** Ich werfe Sky schon täglich ungefähr eine halbe Stunde Bälle, und ich hatte überlegt, so einen Ballwerfer zu kaufen. Dann lass ich das lieber und baue eher mehr Ruhe und Kopfarbeit ein, oder?

**Balu:** Ja, das klingt für mich viel besser. Wenn du mir ständig Bälle hinterherwirfst, schießt mein Körper immer wieder hoch: Augen, Beine, Herz — alles auf „los!“. Ein Ballwerfer würde dieses Aufdrehen eher noch füttern, statt mich runterzubringen.

Für mich fühlt sich Ruhe nach einer wilden Zeit erst mal ungewohnt an, aber sie hilft meinem Kopf wirklich, wieder still zu werden. Besser ist eine klare Mischung aus wenig Aufregung, festen Ruhezeiten und sinnvollen Aufgaben, bei denen ich mit der Nase oder dem Kopf arbeiten darf, ohne dauernd auf Speed zu sein.

So kann mein Körper wieder runterfahren, statt immer nur weiter aufgeladen zu werden. Bei einem Border Collie ist das oft genau der Punkt, an dem ich endlich wieder schlafen kann.

Grounded statements:

- **T03** (advice, knowledge): Wirf nicht noch mehr Bälle, um Sky müde zu machen. – *Warum ist mein Hund nicht ausgelastet? Wie kann ich meinen Hund beschäftigen?*
- **T03** (advice, knowledge): Mach die Spaziergänge nicht länger. – *Mit meinem Hund Gassi zu gehen ist purer Stress.*
- **T03** (explanation, knowledge): Wiederholtes Ballhetzen und längere Spaziergänge können den Hund aufdrehen, ohne ihn wirklich auszulasten. – *Warum ist mein Hund nicht ausgelastet? Wie kann ich meinen Hund beschäftigen?*
- **T03** (advice, knowledge): Mach die Wohnung zum Ruheort: Drinnen wird nicht getobt oder gespielt. – *Ruheort, Entspannung, Zuhause, Wohnung*
- **T03** (advice, knowledge): Platziere Box oder Liegeplatz ruhig und ohne direkten Blick auf Tür oder Fenster. – *Ruheort, Entspannung, Zuhause, Wohnung*
- **T03** (advice, knowledge): Warte erst ab, wenn Sky mit Anstupsen oder Bellen Aufmerksamkeit fordert. – *Agieren, Reagieren*
- **T03** (explanation, knowledge): Wenn du nicht sofort auf Aufmerksamkeitsforderungen reagierst, kann Sky leichter zur Ruhe kommen. – *Ruheort, Entspannung, Zuhause, Wohnung*
- **T03** (explanation, knowledge): Ruhe nach viel Aufregung hilft dem Hund, körperlich und geistig herunterzufahren. – *Ruheort, Entspannung, Zuhause, Wohnung*
- **T03** (advice, knowledge): Biete statt aufputschender Beschäftigung sinnvolle Nasen- oder Kopfaufgaben an. – *Warum ist mein Hund nicht ausgelastet? Wie kann ich meinen Hund beschäftigen?*
- **T03** (explanation, knowledge): Wenig Aufregung, Ruhe und sinnvolle Aufgaben helfen dem Hund, ausgeglichener zu werden. – *Tagesablauf*

</details>

<details><summary>T04 Knurrt am Napf: Tauschgeschäft? (with knowledge)</summary>

**Mensch:** Mein Hund knurrt, wenn ich an seinem Napf vorbeigehe. Im Internet steht, man soll ihm beim Fressen etwas noch Besseres anbieten und tauschen, damit er merkt, dass ich nichts wegnehme. Ist das richtig?

**Balu:** Ich würde mich da nicht auf das Tauschen mit etwas Besserem verlassen. Wenn ich knurre, dann ist mein Instinkt als Jäger und auch mein Instinkt, unser Zuhause zu bewachen, ganz wach: Mein Futter fühlt sich für mich wie Beute an, die ich sichern muss. Wenn du dann nah am Napf vorbeigehst, kribbelt es in meinem Bauch, als müsst ich aufpassen.

Hilfreicher ist für mich: geh vorerst nicht an meinen Napf und lass Kinder weg, solange ich fresse. Noch klarer wird’s für mich, wenn du mein Futter nur noch aus einem Beutel gibst, den du in der Hand hältst. Ich sitze seitlich neben dir und bekomme es erst nach einem Wort wie „Okay“, nach dem ich darf. So bist du derjenige, der das Futter freigibt, ohne dass ich es verteidigen muss.

**Mensch:** Wie übe ich das genau mit Rocky am besten, ohne dass mein 6-jähriges Kind dazwischenkommt? Und soll ich erst mit etwas ganz Unwichtigem anfangen, zum Beispiel einem Spielzeug, damit er versteht, dass Tauschen sich lohnt?

**Balu:** Ich würde das mit Rocky ganz schlicht machen: Dein 6-jähriges Kind bleibt in der Zeit fern, wenn Rocky frisst. So muss ich nicht gleichzeitig fressen und auf kleine flinke Bewegungen achten, das macht meinen Bauch sofort enger. Am ruhigsten ist es, wenn du mein Futter nur noch aus einem Beutel in deiner Hand gibst. Rocky sitzt seitlich neben dir, wartet kurz, schaut dich an, und erst dann sagst du das Wort wie „Okay“, nach dem er darf.

Mit einem Spielzeug würde ich nicht anfangen. Für mich sind solche Dinge eher Beute, und das bringt schnell wieder Spannung rein. Beim Futterbeutel ist die Lage klarer: du verwaltest das Futter, ich muss nichts verteidigen.

Grounded statements:

- **T04** (explanation, knowledge): Der Jagdinstinkt lässt Rocky knurren, weil er sein Futter als Beute sichern will. – *Warum knurrt mein Hund mich an, wenn er frisst?*
- **T04** (explanation, knowledge): Der Territorialinstinkt lässt Rocky die Nähe zum Napf als Bedrohung für sein Futter auffassen. – *Warum knurrt mein Hund mich an, wenn er frisst?*
- **T04** (advice, knowledge): Geh vorerst nicht an Rockys Napf. – *Warum knurrt mein Hund mich an, wenn er frisst?*
- **T04** (advice, knowledge): Halte dein Kind von Rocky fern, solange er frisst. – *Warum knurrt mein Hund mich an, wenn er frisst?*
- **T04** (advice, knowledge): Füttere Rocky nur noch aus einem Futterbeutel. – *Futterbeutel, Napf, Fütterung*
- **T04** (advice, knowledge): Halte den Futterbeutel beim Füttern in der Hand. – *Futterbeutel, Napf, Fütterung*
- **T04** (advice, knowledge): Lass Rocky seitlich neben dir sitzen. – *Futterbeutel, Napf, Fütterung*
- **T04** (advice, knowledge): Lass Rocky erst nach einem Freigabesignal wie „Okay“ fressen. – *Futterbeutel, Napf, Fütterung*
- **T04** (explanation, knowledge): Wenn du den Futterzugang regelst, muss Rocky das Futter nicht selbst verteidigen. – *Warum knurrt mein Hund mich an, wenn er frisst?*
- **T04** (advice, knowledge): Warte mit der Futterfreigabe, bis Rocky kurz abwartet und dich anschaut. – *Wie bringe ich meinem Hund Sitz, Platz, Bleib und Komm bei?*
- **T04** (explanation, knowledge): Spielzeug ist für Rocky ein Beutesymbol, das er instinktiv bewachen kann. – *Ressourcen, Futter, Spielzeuge, Kauartikel*

</details>

<details><summary>T05 Pöbelt an der Leine: Leckerli bei Hundesicht? (with knowledge)</summary>

**Mensch:** Mein Rüde pöbelt an der Leine jeden Hund an. Eine Trainerin auf YouTube sagt, ich soll ihm jedes Mal ein Leckerli geben, sobald er den anderen Hund anschaut. Hilft das?

**Balu:** Aus meiner Hundesicht: eher nein. Wenn ich einen anderen Hund sehe, geht in mir oft mein Instinkt, unser Zuhause zu bewachen, hoch – mein Körper ist schon auf Alarm, bevor ich wieder weich werde. Ein Leckerli in genau dem Moment ändert dieses Gefühl nicht zuverlässig.

Mir hilft zuerst Abstand. Geh mit mir einen großen Bogen, möglichst bevor ich den anderen Hund ganz fest ins Auge bekomme, und lass uns direkte Begegnungen vermeiden. Wenn wir nicht erst in die Spannung hineinlaufen, muss ich gar nicht erst pöbeln.

**Mensch:** Okay, bei unserer Hausrunde kommt uns fast immer ein Hund entgegen, oft erst auf den letzten Metern um die Ecke. Was soll ich dann konkret machen: stehen bleiben, rückwärts gehen, ihn absitzen lassen oder direkt den Bogen laufen?

**Balu:** Ich würde den Bogen nehmen, sobald du ihn noch rechtzeitig packen kannst. Für mich fühlt sich das an wie Luft zwischen uns, und meine Brust bleibt eher locker.

Wenn die Ecke schon zu nah ist, geh hinter etwas Deckendes, zum Beispiel ein Auto, und bring mich auf die abgewandte Seite. Da kann ich den anderen nicht direkt anschauen, und mein Körper fährt langsamer hoch.

Sitz oder Rückwärtsgehen steht so nicht in meiner ersten Hilfe. Mir hilft am meisten: früh ausweichen, Abstand halten, direkte Begegnung verhindern.

Grounded statements:

- **T05** (explanation, knowledge): Ein fremder Hund löst sofort territorialen Alarm aus: Balu will sein Revier verteidigen. – *Warum ist mein Hund anderen Hunden gegenüber aggresiv?*
- **T05** (advice, knowledge): Halte Abstand und geh früh einen großen Bogen, bevor Balu den anderen Hund fixiert. – *Warum ist mein Hund anderen Hunden gegenüber aggresiv?*
- **T05** (advice, knowledge): Vermeide direkte Hundebegegnungen. – *Warum ist mein Hund anderen Hunden gegenüber aggresiv?*
- **T05** (explanation, knowledge): Mit genug Abstand kann Balu andere Hunde wahrnehmen, ohne pöbeln zu müssen. – *Gassi, Gassi gehen, Sicherheitsmanagement*
- **T05** (advice, knowledge): Geh bei einer engen Begegnung hinter ein Auto, damit die Hunde keinen direkten Blickkontakt haben. – *Warum ist mein Hund anderen Hunden gegenüber aggresiv?*
- **T05** (advice, knowledge): Führe Balu auf der vom anderen Hund abgewandten Seite. – *Warum ist mein Hund anderen Hunden gegenüber aggresiv?*

</details>

<details><summary>T06 Kann nicht allein bleiben (with knowledge)</summary>

**Mensch:** Meine Hündin jault und kratzt an der Tür, sobald ich die Wohnung verlasse. Wie bringe ich ihr bei, allein zu bleiben?

**Balu:** Das klingt für mich, als ob dein Hündin nicht gut damit klarkommt, wenn du unser gemeinsames Revier verlässt. Mein Instinkt sagt dann: „Wer hält jetzt Wache?“ Das fühlt sich für mich an wie Spannung im Bauch, die Tür im Blick und Pfoten, die keine Ruhe finden.

Hilfreich ist: Stell eine Box an einen ruhigen, unstrategischen Ort, weit weg von Tür und Fenster. Begrenze den Zugang zum Flur so, dass sie nicht selbst zur Tür kann. Wenn du gehst, muss sie nicht auf Posten sein, sondern darf an ihrem sicheren Platz bleiben. So muss sie nicht selbst die Verantwortung für die Wohnung tragen.

**Mensch:** Luna liegt tagsüber tatsächlich gern im Flur mit Blick auf die Haustür, also genau da, wo sie alles im Blick hat. Ich arbeite drei Tage pro Woche im Büro, deshalb ist das Alleinbleiben bei uns ein Thema.

**Balu:** Dann liegt für mich der Grund ziemlich offen in der Nase: Luna nimmt sich im Flur den Wachposten. Dort kann sie hören, riechen und sehen, wann du gehst und ob draußen etwas passiert. Mein Instinkt, unser Zuhause zu bewachen, springt da sofort an – und genau der hält sie fest.

Für euch hilft erstmal, ihr diesen Platz nicht mehr erreichbar zu machen. Stell ihre Box an einen ruhigen Ort ohne Blick auf die Tür und sperr den Flur mit einem Gitter ab, damit sie nicht selbst zur Haustür kann. So darf sie runterfahren, statt Dienst zu schieben. Nach und nach wird die Wohnung für sie weniger ein Kontrollraum und mehr ein Ruheplatz.

Grounded statements:

- **T06** (explanation, knowledge): Wenn du gehst, bleibt Luna unruhig, weil ihr Territorialinstinkt ihr signalisiert, dass sie das Revier bewachen muss. – *Warum kann mein Hund nicht alleine bleiben?*
- **T06** (advice, knowledge): Richte für deine Abwesenheit eine Box als Ruheplatz ein: ruhig, unstrategisch und ohne Blick auf Haustür oder Fenster. – *Warum kann mein Hund nicht alleine bleiben?*
- **T06** (advice, knowledge): Sperre den Flur mit einem Gitter ab, damit Luna nicht selbstständig zur Haustür kommt. – *Warum kann mein Hund nicht alleine bleiben?*
- **T06** (explanation, knowledge): Luna nutzt den Flur als Wachposten, weil sie von dort die Haustür und Reize von draußen im Blick hat. – *Ruheort, Entspannung, Zuhause, Wohnung*
- **T06** (explanation, knowledge): Box und Flurgitter entlasten Luna von der Wachaufgabe, sodass sie die Wohnung nach und nach als Ruheplatz erlebt. – *Ruheort, Entspannung, Zuhause, Wohnung*

</details>

<details><summary>T07 Bellt, wenn es klingelt (with knowledge)</summary>

**Mensch:** Jedes Mal, wenn es klingelt, rennt mein Hund bellend zur Tür und hört gar nicht mehr auf. Was soll ich machen?

**Balu:** Bei mir fühlt sich das Klingeln an wie: „Achtung, da kommt jemand ins Revier!“ Da springt mein Instinkt, unser Zuhause zu bewachen, sofort an, und dann will ich mit meiner Stimme schon draußen an der Grenze stehen.

Was mir hilft: Mach die Haustür für mich unerreichbar. Stell ein Gitter so hin, dass ich nicht selbst zum Flur komme, und leg meine Box an einen ruhigen Ort, wo ich die Tür nicht sehen kann. Wenn es klingelt, gehst du allein zur Tür. So merke ich mit der Zeit: Du regelst das, ich muss nicht die Alarmglocke spielen.

**Mensch:** Okay, das klingt sinnvoll. Kannst du mir eine einfache Übung zeigen, wie ich Paul beibringe, bei Klingeln ruhig auf seinem Platz zu bleiben?

**Balu:** Ja, ich würde es ganz schlicht halten, damit mein Kopf nicht sofort an der Tür klebt.

Stell Paul erst mal so hin, dass er die Haustür gar nicht selbst erreichen kann, zum Beispiel hinter ein Gitter oder auf seinen festen Platz im ruhigen Raum. Dann klingelt es, und du gehst allein zur Tür. Bleibt er liegen oder sitzen, passiert nichts weiter außer Ruhe. Wenn du wieder zurückkommst und er noch auf seinem Platz ist, bekommt er dort ganz ruhig seine Aufmerksamkeit.

Für mich ist das wie: „Du hältst die Grenze, ich muss nicht losschießen.“ Wenn mein Körper merkt, dass du die Tür übernimmst, wird mein Bellalarm mit der Zeit kleiner.

Grounded statements:

- **T07** (explanation, knowledge): Das Klingeln kündigt für den Hund an, dass jemand Fremdes ins Revier kommt. – *Warum bellt mein Hund, wenn es klingelt?*
- **T07** (explanation, knowledge): Der Territorialinstinkt lässt den Hund bellen, um sein Zuhause zu bewachen. – *Warum bellt mein Hund, wenn es klingelt?*
- **T07** (advice, knowledge): Sperre den Zugang zum Flur und zur Haustür mit einem Gitter ab. – *Warum bellt mein Hund, wenn es klingelt?*
- **T07** (advice, knowledge): Stell die Box an einen ruhigen Ort, von dem aus der Hund die Haustür nicht sieht. – *Warum bellt mein Hund, wenn es klingelt?*
- **T07** (advice, knowledge): Geh beim Klingeln allein zur Tür. – *Warum bellt mein Hund, wenn es klingelt?*
- **T07** (explanation, knowledge): Übernimmt der Mensch die Tür, lernt der Hund, dass er nicht selbst wachen muss, und bellt mit der Zeit weniger. – *Begrenzung*

</details>

<details><summary>T08 Springt Besuch an: ignorieren? (with knowledge)</summary>

**Mensch:** Mein Hund springt jeden Besuch an. Überall liest man, man soll ihn ignorieren und sich wegdrehen, bis er ruhig ist. Mache ich das so richtig?

**Balu:** Ich würde das nicht so machen, wie du es überall liest. Wenn ich Besuch anspringe, ist das für mich kein „Ich freu mich so“, sondern eher ein kräftiges „Halt, nicht weiter!“ aus meinem Instinkt, unser Zuhause zu bewachen.

Wenn du mich dabei einfach nur ignorierst, bleibt mein Bauch oft weiter auf Alarm. Mir hilft mehr, wenn du zwischen mir und dem Besuch bleibst und ganz klar zeigst: Du kümmerst dich darum. Am besten lässt du den Besuch Stück für Stück herein, statt dass er direkt auf mich zukommt.

So fühlt sich das für mich an: weniger Chaos in der Nase, weniger Druck im Brustkorb, mehr Sicherheit durch dich.

**Mensch:** Das hilft mir schon, danke. Was kann ich zusätzlich mit Kira trainieren, damit sie an der Haustür und draußen bei fremden Menschen nicht mehr hochfährt und anspringt?

**Balu:** Ja, ich würde mit Kira vor allem an zwei Dingen arbeiten: Begrenzung in der Wohnung und einen festen Ruheplatz.

Wenn die Haustür spannend ist, darf sie nicht selbst dahin. Ein Gitter oder eine klare Grenze nimmt mir das Gefühl, dass ich alles allein regeln muss. Dazu ein Platz, von dem aus sie Besuch sehen kann, ohne mitten im Geschehen zu sein. Dort liegen, statt zur Tür zu schießen, fühlt sich für mich viel sicherer an.

Draußen hilft mir, wenn du fremde Menschen früh umgehst, bevor ich hochfahre. Also einen Bogen machen und sie auf der abgewandten Seite führen. So lerne ich: Du regelst die Lage, meine Pfoten müssen nicht nach vorn.

Grounded statements:

- **T08** (explanation, knowledge): Das Anspringen von Besuch ist keine Freude, sondern ein territoriales Stoppsignal. – *Wie kann ich meinem Hund abgewöhnen, andere Menschen anzuspringen?*
- **T08** (advice, knowledge): Beim Anspringen den Hund nicht einfach ignorieren. – *Wie kann ich meinem Hund abgewöhnen, andere Menschen anzubellen?*
- **T08** (explanation, knowledge): Wenn der Mensch auf das Warnverhalten nicht reagiert, bleibt der Hund in Alarmbereitschaft. – *Wie kann ich meinem Hund abgewöhnen, andere Menschen anzubellen?*
- **T08** (advice, knowledge): Zwischen Hund und Besuch bleiben und dem Hund erkennbar zeigen, dass man die Situation im Blick hat. – *Wie kann ich meinem Hund abgewöhnen, andere Menschen anzuspringen?*
- **T08** (advice, knowledge): Besuch Stück für Stück hereinlassen, statt ihn direkt auf den Hund zugehen zu lassen. – *Wie kann ich meinem Hund abgewöhnen, andere Menschen anzubellen?*
- **T08** (advice, knowledge): Kira mit einem Gitter oder einer klaren Grenze daran hindern, selbstständig zur Haustür zu laufen. – *Begrenzung*
- **T08** (explanation, knowledge): Durch die Begrenzung lernt der Hund, dass er den Zutritt nicht selbst regeln muss. – *Begrenzung*
- **T08** (advice, knowledge): Kira einen festen Ruheplatz einrichten. – *Ruheort, Entspannung, Zuhause, Wohnung*
- **T08** (advice, knowledge): Kira den Empfang des Besuchs abseits vom Geschehen beobachten lassen. – *Begrenzung*
- **T08** (advice, knowledge): Draußen frühzeitig einen Bogen um fremde Menschen machen, bevor Kira hochfährt. – *Wie kann ich meinem Hund abgewöhnen, andere Menschen anzuspringen?*
- **T08** (explanation, knowledge): Wenn der Mensch erkennbar die Begegnung regelt, muss der Hund nicht mehr selbst nach vorn gehen und eingreifen. – *Wie kann ich meinem Hund abgewöhnen, andere Menschen anzuspringen?*

</details>

