
TEMPLATE_2 = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>FlyGenie</title>
  
  <!-- Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap" rel="stylesheet">
  
  <!-- Tailwind CSS -->
  <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="min-h-screen grid place-items-center bg-white" style="font-family: 'Poppins', sans-serif;">
  
  <!-- Wrapper scales with screen width -->
  <div id="wrapper" class="w-full max-w-[1275px] aspect-[1275/1650] relative overflow-hidden">
    <!-- Main design (fixed base size) -->
    <main id="design" class="absolute top-0 left-0 w-[1275px] h-[1650px] bg-white shadow-xl origin-top-left">
      
      <!-- Hero Section -->
      <section class="hero-section relative w-full h-1/2 bg-[#23408f] overflow-hidden group"> 
        {% if main_image %}
        <svg class="absolute top-0 left-0 w-full h-full"
          viewBox="0 0 100 120"
          preserveAspectRatio="none"
          transform="matrix(-1,0,0,1,0,0)"
          xmlns="http://www.w3.org/2000/svg"
          version="1.1">
          <path d="M 0,0 L 46,0 C 61,0 92,120 0,137 Z"
                fill="none"
                stroke="#d2232a"
                stroke-width="20"
                vector-effect="non-scaling-stroke" />
          <path d="M 0,0 L 46,0 C 61,0 91,120 0,135 Z"
                fill="white" />
          <path d="M 0,0 L 43,0 C 58,0 88,120 0,125 Z"
                fill="none"
                stroke="#23408f"
                stroke-width="20"
                vector-effect="non-scaling-stroke" />
          <clipPath id="image-clip">
            <path d="M 0,0 L 43,0 C 58,0 88,120 0,125 Z" />
          </clipPath>
          <image href="{{ main_image }}"
                 width="100%"
                 height="100%"
                 preserveAspectRatio="xMidYMid slice"
                 clip-path="url(#image-clip)" />
        </svg>
        {% endif %}
      
        {% if property_address %}
        <!-- Address Bar -->
        <div class="absolute right-0 bottom-[10%] w-[35%] text-2xl text-white bg-[#d2232a] h-[7%] flex flex-col justify-center items-center">
          <p class="text-center">{{ property_address }}</p>
        </div>
        {% endif %}
      
        <!-- Text content -->
        <div class="w-[40%] flex flex-col justify-center items-center h-1/2 text-center relative z-10">
          {% if cover_title %}
          <h1 class="text-7xl text-white leading-[1.3] font-extrabold mb-[1%] tracking-[0.1em]">
            {{ cover_title }}
          </h1>
          {% endif %}
          {% if property_price %}
          <div class="w-[60%] h-[2%] bg-[#d2232a] rounded-full">
            <div class="mt-[8%] flex flex-col items-center">
              <p class="italic text-white text-5xl font-extrabold break-all">
                {{ property_price }}
              </p>
            </div>
          </div>
          {% endif %}
        </div>
      </section>
      
      <!-- Description + Image + Bullets Section -->
      <section class="w-full h-[23%] mb-[5%] flex justify-between items-start px-[4%] py-[5%] gap-8">
        
        {% if property_description %}
        <!-- Description -->
        <div class="flex-[3] min-w-0">
          <h2 class="text-5xl font-extrabold  text-[#23408f] leading-tight mb-[3%]">
            Description Title 
          </h2>
          <p class="text-gray-700 text-[26px] leading-[1.1] font-bold tracking-wide break-words">
            {{ property_description }}
          </p>
        </div>
        {% endif %}

        {% if sub_image_2 %}
        <!-- Circular Image -->
        <figure class="flex-shrink-0 w-[26.66%] -mt-[7%] z-50 aspect-square flex justify-center">
          <div class="w-full h-full ring-[10px] ring-[#d2232a] rounded-full overflow-hidden">
            <img class="w-full h-full object-cover"
                 src="{{ sub_image_2 }}"
                 alt="Property overview"/>
          </div>
        </figure>
        {% endif %}

        {% if features %}
        <!-- Bullet Section -->
        <div class="flex-[2] min-w-0">
          <h2 class="text-4xl font-extrabold text-[#23408f] leading-tight tracking-wide mb-6">
            Bullet Features
          </h2>
          <div>
            <ul class="space-y-3 pl-4 list-disc marker:text-black">
              {% for feature in features %}
              <li class="flex items-start text-black font-semibold text-2xl">
                <span class="inline-block w-4 h-4 min-w-[1rem] min-h-[1rem] rounded-full bg-black mt-1.5 mr-3 flex-shrink-0"></span>
                <span class="flex-1">{{ feature }}</span>
              </li>
              {% endfor %}
            </ul>
          </div>
        </div>
        {% endif %}
      </section>
      
      {% if sub_image_1 %}
      <!-- Circular Image -->
      <figure class="absolute top-[32%] left-[2%] w-[26.66%] aspect-square ring-[10px] ring-white rounded-full">
        <img class="w-full h-full object-cover rounded-full"
             src="{{ sub_image_1 }}"
             alt="Interior view 1"/>
      </figure>
      {% endif %}
      
      <!-- Bottom Section -->
      <section class="w-full h-[27%] flex justify-between items-center gap-4 px-[5%] py-[6%]">
        
        {% if sub_image_3 %}
        <!-- Third Circular Image -->
      <figure class="w-[42%] aspect-square flex justify-center pt-4">
  <div class="w-[340px] h-[340px] ring-[10px] ring-[#d2232a] rounded-full overflow-hidden">
    <img class="w-full h-full object-cover"
         src="{{ sub_image_3 }}"
         alt="Interior view 2"/>
  </div>
</figure>

        {% endif %}

        <!-- Company Info -->
        <div class="flex-1 flex flex-col justify-center text-left min-w-0">
          {% if company_name %}
          <h3 class="text-4xl font-extrabold text-[#23408f] leading-tight mb-6 tracking-[0.01em]">
            {{ company_name }}
          </h3>
          {% endif %}
          {% if agent_name %}
          <h4 class="text-5xl font-extrabold text-[#23408f] leading-tight mb-2 tracking-[0.1em]">
            {{ agent_name }}
          </h4>
          {% endif %}
          {% if license_no %}
          <p class="text-2xl font-bold text-gray-900 mb-4 tracking-[0.1em]">
            {{ license_no }}
          </p>
          {% endif %}
          <div class="space-y-2">
            {% if phone %}<p class="text-3xl font-extrabold text-black tracking-[0.1em]">{{ phone }}</p>{% endif %}
            {% if contact_email %}<p class="text-3xl text-black font-extrabold tracking-[0.1em]">{{ contact_email }}</p>{% endif %}
            {% if website_url %}<p class="text-3xl text-black font-extrabold tracking-[0.1em]">{{ website_url }}</p>{% endif %}
          </div>
        </div>

        {% if profile_picture %}
        <!-- Agent Photo -->
        <figure class="w-[17%] h-[80%] flex justify-center">
          <div class="w-full h-auto ring-[6px] ring-[#23408f] overflow-hidden rounded-xs">
            <img class="w-full h-full object-cover"
                 src="{{ profile_picture }}"
                 alt="Real Estate Agent"/>
          </div>
        </figure>
        {% endif %}
      </section>

    </main>
  </div>
  
  <!-- Scaling Script -->
  <script>
    function scaleDesign() {
      const wrapper = document.getElementById('wrapper');
      const design = document.getElementById('design');
      const scale = wrapper.offsetWidth / 1275; // base width
      design.style.transform = `scale(${scale})`;
    }
    window.addEventListener('resize', scaleDesign);
    window.addEventListener('load', scaleDesign);
  </script>
</body>
</html>"""
