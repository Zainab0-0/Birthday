import streamlit as st
import time

# Set page title and icon
st.set_page_config(page_title="Happy Birthday Bestie! ✨", page_icon="💖", layout="centered")

# Custom CSS to style the page nicely for mobile screens
st.markdown("""
    <style>
    .main { background-color: #FFF0F5; } 
    h1 { color: #C71585; text-align: center; font-family: 'Arial'; } 
    h3 { color: #4B0082; text-align: center; font-family: 'Arial'; }
    
    /* التعديل الجديد للون الأزرار بنفسجي فاتح والكتابة بنفسجي غامق */
    .stButton>button {
        background-color: #D6BBF5; 
        color: #4A148C; 
        border-radius: 20px;
        width: 100%; 
        border: none;
        padding: 10px;
        font-weight: bold;
        margin-bottom: 12px;
    }
    .stButton>button:hover { 
        background-color: #C19EE0; 
        color: #4A148C; 
    }
    </style>
""", unsafe_allow_html=True)

# Header info
st.title("🎉Happy Birthday Bitchi!🎉")
st.write("### To the best person in the world 💖")
st.write("---")

# Visual Balloon effect on load

st.balloons()

# Button 1: The Main Birthday Message
if st.button("💌 A Message From My Heart"):
    st.info("""
    To my soul,
    
    Happy Birthday to the most amazing person in my life! 🌟 

    My little angel, my soulmate, the joy of my heart, and my brightness...
    Today is not just an ordinary day on the calendar; it is the most beautiful alignment of numbers. It is the day you were born to light up the darkness of this world, leaving an everlasting glow in my life that will never fade.
    I remember the days of how we used to be, how we went through those breakdowns, miserable times, and dark phases together. Today, I look at us with immense gratitude because we crossed all those storms side by side. I stand here writing to you everything in my mind and heart, without any fear or hesitation of failing to describe what you truly mean to me.
    You are not just a passing friend; you are my Wateen (my life vein), and the gentle breeze carrying the scent of safety that rescues me from the madness and exhaustion of life. I fear for you even from the harsh blowing winds, and I worry that the cruelty of people might scratch your delicate soul. Your pure butterfly-like heart deserves nothing but absolute peace and joy. With strangers, I put on my masks, but with you, I return to being a spontaneous child living without restrictions.
    In your new year, I pray to God to grant you a deep, unshakeable inner peace that matches the purity of your heart. May your days blossom with all the wishes you have long waited for, and may your pure soul never be touched by disappointment or sorrow. I will always be here—your companion, your safe haven, and the shoulder your heart leans on with eyes blindly closed in total trust.
    
    I love you, my little angel, and my everything.. May every year find you a part of my soul and completely well! 🫂🤍
    """)

# Button 2: Inside Jokes / Memories
if st.button("😂 Our Unforgettable Memories"):
    st.warning("""
    Do you remember...
    * Those random late-night laughs? 🤣
    * The inside jokes that only we understand? 👀
    * How we used to laugh non-stop during class without the teacher even noticing? 😂
    * When we completely twisted our words while talking and ended up bursting into laughter? 🗣️
    * Those funny moments when one of us got caught red-handed and couldn't even escape the situation? 🤫
    * When the camera suddenly turned on by mistake during our video calls? 📸
    * The surprise I made for you with the that made you cry happy tears? 💖
    * The long, emotional letters I used to write to you just to express my love? 📝
    * How we can understand exactly what each other is thinking with just a single, silent look across a crowded room? 🎭
    * When we both share a new song and it instantly becomes "our song" that we repeat a million times? 🎶
    * The millions of screenshots we send each other just to analyze a single conversation together? 💬
    * How we always plan to be productive and study early, but end up procrastinating together until the very last minute? 🫠
    * When one of us is having a down day, and the other turns into a full-time motivational speaker just to bring her smile back? 👑
    
    Life would be so boring without you!
    """)

# Button 3: Birthday Wishes
if st.button("🌟 My Wishes For You"):
    st.success("""
    For this new chapter of your life, I wish you: 
    * ✨ An unwavering inner peace and a tranquil heart that never knows sadness.
    * ✨ To always remember how incredibly precious you are, and that your presence is anything but ordinary.
    * ✨ A new year where your days blossom with everything you have longed for.
    * ✨ A constant strength, wisdom, and light to guide you through your new chapter.
    * ✨ No disappointment ever touching or wounding your delicate, pure soul.
    * ✨ To be always surrounded by people who love you sincerely, just as you deserve.
    * ✨ A beautiful year where your eyes never know sadness, and your heart tastes nothing but joy. 
    
    Keep shining, birthday girl! 🎂👑
    """)

# Button 4: The 100 Reasons List
if st.button("💖 100 Reasons Why I Love You"):
    st.info("""
    100 Reasons Why I Love You
    
    1. The specific way you pronounce certain words.
    2. The sparkle in your eyes whenever you talk about something you love and are passionate about.
    3. The tone of your voice when you first wake up.
    4. Your calmness in the middle of chaos.
    5. The way you move your hands when explaining something with enthusiasm.
    6. The way you space out when you are thinking deeply.
    7. Your scent that fills the room and lingers on my clothes.
    8. The neat way you organize your personal belongings.
    9. Your genuine, effortless laughter that comes straight from the heart.
    10. The way you furrow your eyebrows when you are deeply focused.
    11. Your love for the food you either make yourself or choose for me.
    12. How you notice the little details of the streets and places we walk through.
    13. Your way of greeting me that makes me feel like the most important person in the world.
    14. Your gentle way of calming my mind whenever I start overthinking.
    15. The way you hum along to songs without even realizing it.
    16. Your love for peace, quiet, and cozy atmospheres.
    17. Your unique taste in choosing your clothes and colors.
    18. How you make even the most mundane, ordinary things feel like a beautiful adventure.
    19. Your quick glance at me in the middle of a crowded room just to make sure I am okay.
    20. The way you admire the rain or the beauty of a sunset.
    21. The cute stubbornness you show when standing up for your opinion.
    22. Your unique ability to completely absorb my anger and soothe my sadness in seconds.
    23. Your kindness and love toward animals.
    24. Your muffled laugh when you try your best to stay serious in a formal situation.
    25. Your simplicity and genuineness in every single action.
    26. Because you make me feel heard and understood without needing to justify myself.
    27. The instant wave of comfort I get the moment your name pops up on my screen.
    28. Because you inspire patience and serenity within my heart.
    29. You make me see myself in a much more beautiful light and believe in my capabilities.
    30. With you, I can completely be myself without wearing any masks.
    31. Because you turn any bad or ordinary day into a warm one with just a single word.
    32. The deep sense of safety that lets me sleep with total peace of mind.
    33. Because you read my thoughts and know what is wrong before I even speak.
    34. You make me feel that my flaws are perfectly natural and completely accepted by you.
    35. Because you are the backbone I can lean on with my eyes blindly closed.
    36. With you, the hardest days pass by much faster and lighter.
    37. Because you give me my personal space without ever making me feel guilty.
    38. The comforting feeling of knowing that there is someone in this world who is always on my side.
    39. Because you beautifully fill the emptiness in my heart and thoughts.
    40. With you, even silence is incredibly comfortable and free of any tension or awkwardness.
    41. Because you inspire me to strive to be a better person every single day.
    42. Your encouraging words that instantly restore my passion whenever I lose it.
    43. Because you make me feel incredibly lucky and special just to have you in my life.
    44. With you, life's minor battles become so much easier to face.
    45. Because you make me realize my self-worth and how much I truly matter to you.
    46. You make me smile to myself just by remembering a random moment we shared.
    47. Because you are my absolute first and last refuge whenever the world exhausts me.
    48. The beautiful reassurance that your love for me is entirely unconditional and boundless.
    49. Because you always help me see the silver lining in every single problem.
    50. With you, I feel at home, no matter where we are.
    51. Our long, deep late-night discussions that start out of nowhere and keep us up for hours.
    52. The inside jokes and memes that only the two of us understand.
    53. How we planned small, simple things together that turned into unforgettable memories.
    54. Your unwavering presence by my side when everyone else was too busy for me.
    55. The special songs that became deeply tied to us and represent our bond.
    56. Every single time you sent me a random message just because I crossed your mind.
    57. How fiercely we defend and protect each other in front of anyone else.
    58. The moments we laughed until our stomachs hurt over the silliest little things.
    59. The long voice notes where you enthusiastically tell me all about your day.
    60. The deep secrets and confessions that no other soul in the world knows but us.
    61. How you constantly remind me of things about myself that I had completely forgotten.
    62. The times we were both exhausted, but just being together made everything bearable.
    63. Your immense support for my smallest achievements as if they were the biggest victories on earth.
    64. Your sweet, comforting way of consoling me whenever I am sad or stressed out.
    65. Every single time we both compromised on something just to make each other happy.
    66. The little promises we share, knowing deep down that you will always keep them.
    67. Your way of bringing up new topics just to keep the conversation going between us.
    68. How deeply we protect each other's feelings from even the slightest hurtful word.
    69. The beautiful way we resolve our arguments without ever holding a grudge.
    70. How you notice the tiny details that bring me joy and surprise me with them out of nowhere.
    71. When you remind me of my prayers or things that genuinely benefit my future.
    72. The old memories that make us burst out laughing all over again every time we revisit them.
    73. Your beautiful way of including me in your future plans and your upcoming steps.
    74. The times I was downcast, and you tried every possible way just to make me smile.
    75. Because every single day spent with you is a fresh start to a beautiful new memory.
    76. Your maturity and balanced approach when dealing with highly complex matters.
    77. Your open-mindedness and beautiful acceptance of differences.
    78. Your smart and efficient way of managing your time and energy.
    79. Your grounded realism that rescues me from overthinking and unnecessary anxieties.
    80. Your profound respect for people's privacy, personal boundaries, and feelings.
    81. Your incredible calmness during moments when everyone else seems to lose control.
    82. Your high ambition and constant drive to learn, grow, and improve yourself.
    83. Because you are a deeply dependable person who never, ever lets me down.
    84. Your ability to turn any predicament or challenge into a valuable lesson we can learn and laugh from.
    85. Your perfect capability to balance serious moments with fun, laughter, and lightheartedness.
    86. Your sophisticated and respectful way of debating, even when you completely disagree.
    87. Your immense self-pride and your strong principles that you never compromise on.
    88. Because you genuinely learn from your mistakes and make sure not to repeat them.
    89. Your brilliant way of breaking down large, daunting problems into simple, manageable pieces.
    90. Your passion and relentless determination to succeed, which makes me so proud of every step you take.
    91. Your sheer courage to admit your mistakes and apologize whenever you are wrong.
    92. Your deeply respectful attitude toward everyone, completely regardless of who they are.
    93. Because you truly know how to appreciate the sentimental, small, and meaningful things in life.
    94. Your laser focus on your personal goals without ever being affected by negative opinions.
    95. Your natural way of radiating positive energy and light into any room you walk into.
    96. Your sharp social intelligence and your incredible ability to understand people quickly.
    97. Because you are an entirely authentic, transparent person who despises mind games.
    98. Your immense generosity and your pure, kind soul toward both loved ones and strangers.
    99. Because you beautifully mirror everything that is pure, good, and bright in this world.
    100. And because life without your presence, your brilliant mind, and your beautiful soul would have no flavor at all.
    
    1 Reason why I don't love you
    1. Really? FUCK YOU!
    """)

# Footer
st.write("---")
st.markdown("<p style='text-align: center; color: #DB7093; font-style: italic;'>Made with love ❤️</p>", unsafe_allow_html=True)