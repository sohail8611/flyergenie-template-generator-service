
TEMPLATE_15= """<!DOCTYPE html>  
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>{{ 'Real Estate Flyer' }}</title>
  <!-- Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link
    href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap"
    rel="stylesheet"
  />
  <!-- Tailwind CSS -->
  <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="h-screen grid place-items-center bg-white font-[Poppins,sans-serif]">
  <div class="w-[1275px] aspect-[1275/1650] relative overflow-hidden">
    <!-- Main stays fixed at design size -->
    <main class="relative bg-white shadow-xl overflow-hidden w-[1275px] h-[1650px] origin-top-left">

      <!-- Header Bar -->
      <div class="bg-[#8B9D8F] h-[11%] px-8 py-2 text-[#2C3530] flex justify-center items-center">
        <div class="flex justify-between items-center w-full max-w-none">
          <!-- Left Column -->
          <div>
            <span class="text-4xl font-bold block mb-0">Property Address</span>
            {% if property_address %}
            <p class="text-4xl font-normal mt-4">{{ property_address }}</p>
            {% endif %}
          </div>
          <!-- Right Column -->
          {% if company_name %}
          <span class="text-4xl font-semibold">{{ company_name }}</span>
          {% endif %}
        </div>
      </div>

      <!-- Main Property Image -->
      {% if main_image %}
      <div class="relative h-[27%]">
        <img src="{{ main_image }}" alt="Main Property" class="w-full h-full object-cover"/>
      </div>
      {% endif %}

      <!-- FOR SALE Banner -->
      <div class="bg-[#2C3530] h-[8%] flex items-center justify-center text-center">
        <div class="flex items-center justify-center gap-4">
          {% if cover_title %}
            <span class="text-white font-bold text-7xl">{{ cover_title }}</span>
          {% endif %}
          {% if property_price %}
            <span class="text-white font-normal text-7xl">{{ property_price }}</span>
          {% endif %}
        </div>
      </div>

      <!-- Content Section with Green Background -->
      <div class="relative bg-gradient-to-b from-[#414C46]/80 to-[#8c9e94] ">
        <!-- Interior Images Row -->
        <div class="flex gap-4 h-[350px] px-10">
          {% if sub_image_1 %}
          <div class="flex-1">
            <img src="{{ sub_image_1 }}" alt="Interior 1" class="w-full h-full object-cover rounded"/>
          </div>
          {% endif %}
          {% if sub_image_2 %}
          <div class="flex-1">
            <img src="{{ sub_image_2 }}" alt="Interior 2" class="w-full h-full object-cover rounded"/>
          </div>
          {% endif %}
          {% if sub_image_3 %}
          <div class="flex-1">
            <img src="{{ sub_image_3 }}" alt="Interior 3" class="w-full h-full object-cover rounded"/>
          </div>
          {% endif %}
        </div>

        <!-- Description and Features Section -->
        <div class="flex justify-between items-start px-10">
          <div class="w-[60%] pr-16">
            <h3 class="font-semibold text-5xl text-[#37413B] mb-4">DESCRIPTION TITLE</h3>
            {% if property_description %}
            <p class="text-3xl text-[#E9ECEA] leading-[1.3em]">{{ property_description }}</p>
            {% endif %}
          </div>
          <div class="w-[40%] h-[40%] text-right">
            {% if features %}
            <h3 class="font-semibold text-5xl text-[#37413B] mt-1 mb-2">MORE FEATURES</h3>
            <div class="space-y-2 text-4xl text-[#E9ECEA] inline-block text-right">
              {% for feature in features %}
              <p>{{ feature }}</p>
              {% endfor %}
            </div>
            {% endif %}
          </div>
        </div>

        <!-- SVG Wave -->
        <svg class="w-full h-24" viewBox="0 0 1440 120" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="none">
          <path fill="white" d="M0,80 C580,180 1280,0 1840,80 L1240,280 L0,170 Z"></path>
        </svg>
      </div>

      <!-- Agent Section -->
      <div class="px-4 py-0 h-[10%] bg-white">
        <div class="relative flex items-end">
          <!-- Agent Photo -->
          {% if profile_picture %}
          <div class="absolute bottom-8 left-0 w-[200px] h-[180px] z-10 overflow-hidden">
            <img src="{{ profile_picture }}" alt="{{ agent_name if agent_name else 'Agent' }}" class="w-full h-full object-cover"/>
          </div>
          {% endif %}

          <!-- Agent Info -->
          <div class="flex-grow mb-8 {% if profile_picture %}pl-[220px]{% endif %}">
            {% if agent_name %}
            <h3 class="font-semibold text-6xl text-[#2C3530] mb-0">{{ agent_name }}</h3>
            {% endif %}
            {% if license_no %}
            <p class="text-4xl text-gray-600 mb-2">License Number: {{ license_no }}</p>
            {% endif %}
          </div>

          <!-- Contact Info -->
          <div class="text-right text-gray-600 mb-[20px]">
            {% if phone %}
            <div class="font-normal text-5xl text-[#2C3530] mb-1">{{ phone }}</div>
            {% endif %}
            {% if contact_email %}
            <div class="font-normal text-3xl text-[#2C3530]/80 mb-1">{{ contact_email }}</div>
            {% endif %}
            {% if website_url %}
            <div class="font-normal text-3xl text-[#2C3530]/80 mb-1">{{ website_url }}</div>
            {% endif %}
          </div>
        </div>
      </div>

    </main>
  </div>

  <script>
    function scaleDesign() {
      const wrapper = document.querySelector('[class*="aspect-"]');
      const main = wrapper.querySelector('main');
      const scale = wrapper.offsetWidth / 1275;
      main.style.transform = `scale(${scale})`;
    }
    window.addEventListener('resize', scaleDesign);
    window.addEventListener('load', scaleDesign);
  </script>
</body>
</html>"""
