TEMPLATE_5 = """<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>FlyGenie</title>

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
  <body class="h-full grid place-items-center bg-white font-poppins">
    <!-- Main Container -->
    <main class="relative w-[1275px] h-[1650px] bg-white overflow-hidden shadow-xl">
      
      <!-- Top Bar -->
      {% if property_address %}
      <div class="w-full h-[3%] bg-[#23408f] flex items-center justify-center">
        <p class="text-white text-3xl tracking-[0.1em] font-bold leading-tight">
          {{ property_address }}
        </p>
      </div>
      {% endif %}

      <!-- Image Section with SVG -->
      <div class="relative w-full h-[1200px]">
        <svg class="absolute w-full h-full" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1700 1200" preserveAspectRatio="none">
          <defs>
            <clipPath id="bottomClip">
              <path d="M0 0 L0 1200 C600 500 1100 500 1900 880 L1700 0 Z"/>
            </clipPath>
          </defs>

          <!-- Background image clipped to shape -->
          {% if main_image %}
          <image href="{{ main_image }}"
                 width="100%" height="100%" clip-path="url(#bottomClip)" preserveAspectRatio="xMidYMid slice" />
          {% endif %}

          <!-- Grey overlay INSIDE clipped shape -->
          <path d="M0 200 C600 650 1100 550 1800 520 L1800 1200 L0 1200 Z"
                fill="#6c6b70" fill-opacity="0.7" clip-path="url(#bottomClip)" />

          <!-- White stroke outline -->
          <path d="M0 200 C600 650 1100 550 1800 520"
                fill="none" stroke="white" stroke-width="5"/>
        </svg>

        <!-- Overlay Content -->
        <div class="absolute inset-0 flex flex-col justify-center pl-12 z-10">
          <div class="self-start">
            {% if cover_title %}
            <div class="inline-block">
              <p class="text-white text-5xl font-extrabold uppercase mb-2 tracking-[0.2em]">
                {{ cover_title }}
              </p>
              <div class="h-2 bg-red-600 mt-2 rounded w-full"></div>
            </div>
            {% endif %}
          </div>
        
          {% if property_price %}
          <p class="text-white text-7xl font-normal mt-4 tracking-wide drop-shadow-md">
            {{ property_price }}
          </p>
          {% endif %}
        </div>
      </div>

      <!-- Description Section -->
      {% if property_description %}
      <div class="absolute left-[10%] bottom-[52%] px-12 w-full flex justify-center items-center">
        <div>
          <h2 class="text-[32px] uppercase text-center font-extrabold text-[#23408f]  mb-4">
            Description Title
          </h2>
        </div>
      </div>
      <div>
        <p class="text-black text-2xl absolute w-1/2 left-[40%] bottom-[41%]">
          {{ property_description }}
        </p>
      </div>
      {% endif %}

      <!-- Features + Sub Images -->
      <div class="relative left-[0%] bottom-[15%] flex gap-8 w-full">
        {% if features %}
        <div class="p-[30px] relative left-[10%]">
          <h2 class="text-4xl uppercase font-extrabold text-[#23408f] leading-tight tracking-wide mb-[10%]">
            Bullet Features
          </h2>
          <ul class="space-y-2 pl-10 list-disc marker:text-black break-inside-avoid">
            {% for feature in features %}
            <li class="text-black text-3xl tracking-wide whitespace-nowrap">{{ feature }}</li>
            {% endfor %}
          </ul>
        </div>
        {% endif %}
      
     <div class="flex flex-1 gap-4 justify-end">
  {% set images = [] %}
  {% if sub_image_1 %}
    {% set _ = images.append(sub_image_1) %}
  {% endif %}
  {% if sub_image_2 %}
    {% set _ = images.append(sub_image_2) %}
  {% endif %}

  {% for image in images %}
  <div class="w-[350px] h-[370px] overflow-hidden flex-shrink-0">
    <img
      class="w-full h-full object-cover object-center"
      src="{{ image }}"
      alt="Interior view"
    />
  </div>
  {% endfor %}
</div>


      </div>

      <!-- Agent Section -->
      {% if agent_name or license_no or company_name or profile_picture or phone or contact_email or website_url %}
      <div class="relative left-[5%] bottom-[14%] flex">
        <div class="w-[40%] p-[20px] flex flex-col items-start justify-end">
          {% if agent_name %}
          <h3 class="text-5xl font-extrabold text-[#23408f] mb-2 tracking-[0.1em]">
            {{ agent_name }}
          </h3>
          {% endif %}
        
          {% if license_no %}
          <p class="text-2xl font-bold text-gray-600 mb-0 tracking-[0.1em]">
            {{ license_no }}
          </p>
          {% endif %}

          {% if company_name %}
          <h3 class="text-5xl font-bold text-[black] leading-tight mb-3 tracking-[0.1em]">
            {{ company_name }}
          </h3>
          {% endif %}
        </div>

        {% if profile_picture %}
        <div>
          <figure class="w-[150px] h-[220px] mt-[10%] ring-[6px] ring-black">
            <img class="w-full h-full object-cover" src="{{ profile_picture }}" alt="Real Estate Agent"/>
          </figure>
        </div>
        {% endif %}

        <div class="w-[50%] mt-[50px] flex justify-center">
          <div>
            <div class="bg-red-600 w-2 h-[230px]"></div>
          </div>
          <div class="p-12">
            <div class="space-y-3">
              {% if phone %}
              <p class="text-4xl font-extrabold text-black tracking-[0.2em]">
                {{ phone }}
              </p>
              {% endif %}
              
              {% if contact_email %}
              <p class="text-3xl text-gray-700 font-bold tracking-[0.2em]">
                {{ contact_email }}
              </p>
              {% endif %}
              
              {% if website_url %}
              <p class="text-3xl text-gray-700 font-bold tracking-[0.2em]">
                {{ website_url }}
              </p>
              {% endif %}
            </div>
          </div>
        </div>
      </div>
      {% endif %}
    </main>
  </body>
</html>
"""