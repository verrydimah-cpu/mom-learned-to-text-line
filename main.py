"""Mom Just Learned to Text: The One-Liner (pot $2 top 5).

Brief: one text from a mom who just learned texting, <=120 chars,
sounds like a real mom (caps/autocorrect/wrong group), big laugh,
sharp fast twist, specific texting detail, economical. English.

16 candidates (char counts via len()):
1 (102) MOM: I SENT THIS TO THE FAMILY GROUP INSTEAD OF YOUR DAD. EVERYONE, PRETEND THIS IS A MEATLOAF RECIPE.
2 (108) MOM: why is my phone yelling in caps. also who is autocorrect and why does he keep changing 'soup' to 'soul'
3 (101) MOM: I learned emojis. This one means eggplant for dinner, right? Your aunt just left the group chat.
4 (99) MOM: I googled 'how to text my son' and now I have 47 tabs open and a coupon for a cruise. Call me.
5 (105) MOM: your sister taught me voice-to-text. I whispered 'buy eggs' and it sent my list to the church group.
6 (106) MOM: I LEARNED TO TEXT. WHY IS EVERYONE SHOUTING BACK? ALSO I LIKED YOUR EX'S PHOTO FROM 2019 BY ACCIDENT.
7 (111) MOM: I tried to send a heart and sent a location pin instead. Now Dad thinks I'm lost at Target. I'm at Target.
8 (105) MOM: I JUST LEARNED TEXTING. THIS TOOK 20 MINUTES. YOUR FATHER SAYS HI. HE'S WATCHED ME TYPE SINCE LUNCH.
9 (104) MOM: I learned to text!! The exclamation points mean I'm excited!!!! Also I can't find the period button
10 (102) Hi sweetie, it's Mom texting. I typed this at the grocery store in aisle 3. I'm still here. Send milk.
11 (115) MOM: I learned copy-paste. I copy-pasted your text back to you. I don't know how to stop. I don't know how to stop.
12 (106) MOM: autocorrect changed 'dinner at 6' to 'dinner at 6, bring your girlfriend'. So. Bring your girlfriend.
13 (111) MOM: I learned to text and accidentally joined a group chat called 'Book Club'. I don't read. I bring wine now.
14 (112) MOM: This is Mom. I am texting. The phone keeps suggesting words. It suggested 'divorce'. I only typed 'dinner'.
15 (102) MOM: I LEARNED EMOJIS. I SENT YOUR BOSS A WINK INSTEAD OF YOU. HE REPLIED. WE'RE HAVING LUNCH TUESDAY.
16 (105) MOM: I learned to text. Please call me so I can tell you I texted. Love, Mom (this is Mom, from my phone)

Tournament (pairwise, one-clause reasons):
R16: 1>2 wrong-group beats caps-only; 4>3 cruise coupon more specific;
5>6 church-group twist sharper; 7>8 location-pin twist faster;
10>9 aisle-3 image concrete; 12>11 girlfriend turn bigger;
14>13 divorce suggestion darker/funnier; 15>16 boss lunch escalation wins.
QF: 4>1 tabs detail fresher; 7>5 double twist beats single;
12>10 autocorrect payoff stronger; 15>14 boss reply raises stakes.
SF: 7>4 heart-vs-location instantly visual; 15>12 wrong-recipient escalates more.
Final: 7>15 dad-thinks-lost/actually-lost is the cleanest double twist.

Revisions of winner #7:
Draft (111): MOM: I tried to send a heart and sent a location pin instead. Now Dad thinks I'm lost at Target. I'm at Target.
Rev1 sharpen twist (119): MOM: I TRIED TO SEND A HEART AND SENT MY LOCATION INSTEAD. YOUR DAD THINKS I'M LOST AT TARGET. I AM AT TARGET. AISLE 9.
Rev2 compress + read-aloud (111): final ENTRY below; caps dropped so
"Aisle 9." lands deadpan, commas speed the setup.

REVISION 3 (post-check polish): re-read the final line aloud and
re-checked each beat: (1) heart-vs-location is an instantly visual,
specific texting mistake; (2) "Dad thinks I'm lost at Target" sets
up a false alarm; (3) "I am at Target. Aisle 9." confirms it deadpan
with a concrete aisle number, so the twist lands twice. No word
could be cut or swapped without weakening that timing, and at
111/120 chars it already sits comfortably inside the limit, so the
line is kept exactly as-is. The code below was hardened instead:
an explicit length assert guards the 120-char cap, and the entry is
written as explicit UTF-8 bytes with no trailing newline.
"""

import os

ENTRY = "MOM: I tried to send a heart, sent my location instead. Dad thinks I'm lost at Target. I am at Target. Aisle 9."


def main():
    assert 1 <= len(ENTRY) <= 120, f"ENTRY must be 1-120 chars, got {len(ENTRY)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
