---
dg-publish: false
---
#ignore
### Things to do:
- Parcels and mails sent with pigeons, or seagulls (from quest unknown depths)
- jean top of loures castle
	spider silk
	centipede gland
	viper's gland
	mantis' eye

![[Pasted image 20260701204519.png]]
![[Pasted image 20260702193759.png]]

Ideas things to say to write :
- GMs place in the world
- Emerald Dawn (Luathas Aosdan tellng the guy to take control of the Knights)

Ruc event by law

/////////


- Hy-brasyl actually drowning vs Hy-brasyl on the continent but floods receeded
- Kadath actually north vs not (or not anymore)


```dataview
TABLE length(rows) AS "mentions"
FLATTEN file.outlinks AS "outlink"
WHERE
    !outlink.file
    AND !endswith(meta(outlink).path, ".svg")
    AND !endswith(meta(outlink).path, ".png")
    AND !endswith(meta(outlink).path, ".jpg")
GROUP BY link(meta(outlink).path) AS "note"
WHERE length(rows) >= 5
SORT length(rows) DESC
LIMIT 50
```




//////////

*Before getting killed*

Absobel: So it is the only way...
Medas: ...
Absobel: Then do it.

*Inside : no talking, maybe some ...*

*In front of Deoch*

Absobel: 
M-My Lord...
*She kneels, her legs failing before the divine presence.*
I dreamt of this day...
I was born and lived in Suomi
A mundane life, monotone, never changing.
We lived in fear, in fear of the dark, 
in fear of those monsters that surrounded us.
But still, I dreamt. I dreamt of a better life. I dreamt of escaping the shackles that binded me to this forsaken land. I dreamt of having the will to escape my condition. 
Though they were just dreams of a young child, whose spirit was slowly eroded by the mindless chores of life.
They persisted though
a small yearning when seeing sun rays through leaves
a hope when finding a bud under the frozen earth
a stirr of the heart when 

//////////


![[Spell tree.svg]]