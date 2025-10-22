TEMPLATE_11 = """<!DOCTYPE html> 
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>Real Estate Flyer</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap" rel="stylesheet">
</head>
<body class="h-screen grid place-items-center bg-gray-100 font-[Poppins,sans-serif]">
  <div class="w-[1275px] aspect-[1275/1650] relative overflow-hidden">
    <main class="relative w-[1275px] h-[1650px] bg-white shadow-lg overflow-hidden rounded-lg">

    <!-- Top Bar -->
    <div class="flex h-[4%] justify-between items-center bg-[#868071] font-medium text-white text-3xl px-10 py-4">
      {% if property_address %}<span>{{ property_address }}</span>{% endif %}
      {% if company_name %}<span>{{ company_name }}</span>{% endif %}
    </div>

    <!-- Grey + Image Section with curved bottom -->
    <div class="relative h-[87%] overflow-hidden" style="position: relative;">
      <!-- Left Grey Background -->
      <div class="absolute inset-0 bg-[#545d5a]" 
           style="clip-path: polygon(0 0, 63% 0, 48% 40%, 43% 70%, 38% 100%, 0 100%);">
      </div>

      <!-- Right Images -->
      <div class="absolute inset-0 flex flex-col" 
           style="clip-path: polygon(63% 0, 100% 0, 100% 100%, 38% 100%, 43% 70%, 48% 40%);">
        {% if sub_image_1 %}
        <div class="flex-1 overflow-hidden">
          <img src="{{ sub_image_1 }}" alt="house exterior" class="w-full h-full object-cover"/>
        </div>
        {% endif %}
        {% if sub_image_2 %}
        <div class="flex-1 overflow-hidden">
          <img src="{{ sub_image_2 }}" alt="house front" class="w-full h-full object-cover"/>
        </div>
        {% endif %}
        {% if sub_image_3 %}
        <div class="flex-1 overflow-hidden">
          <img src="{{ sub_image_3 }}" alt="house interior" class="w-full h-full object-cover"/>
        </div>
        {% endif %}
      </div>

      <!-- Text Content -->
      <div class="absolute inset-0 px-10 py-12 text-white flex flex-col justify-between">
        <div>
          {% if cover_title %}<h1 class="text-7xl font-extrabold w-[50%] break-all">{{ cover_title }}</h1>{% endif %}
          {% if property_price %}<p class="text-8xl font-normal mt-[2%]  w-[40%]">{{ property_price }}</p>{% endif %}

          {% if property_description %}
          <h2 class="mt-6 font-extrabold text-5xl leading-tight tracking-[0.2em] uppercase">Description Title</h2>
          <p class="text-[32px] mt-2 font-normal leading-relaxed max-w-[45%]">
            {{ property_description }}
          </p>
          {% endif %}
        </div>

        <!-- More Features -->
        {% if features %}
      <div class="mt-0 absolute top-[65%] left-0">
  <div class="bg-[#f0ddcc] uppercase text-[#545d5a] text-5xl px-8 py-3 rounded-r-full font-medium w-fit relative left-0 shadow-lg">
    MORE FEATURES
  </div>
  <div class="mt-6 text-white space-y-3 pl-8">
    {% for feature in features %}
      <p class="text-3xl font-semibold tracking-[0.1em]">{{ feature }}</p>
    {% endfor %}
  </div>
</div>

        {% endif %}
      </div>

      <!-- Bottom Curve -->
      <div class="absolute bottom-0 left-0 w-full h-[140px] bg-[#dbcebd]" 
           style="clip-path: path('M0,120 C200,200 800,0 1460,100 L1260,200 L0,200 Z');">
      </div>
    </div>

<!-- Agent Section -->
<div class="bg-[#dbcebd] px-10 py-6 min-h-48 relative">
  {% if profile_picture %}
  <div class="absolute left-10 -top-8 w-32 h-32 overflow-hidden ring-4 ring-white shadow-lg">
    <img src="{{ profile_picture }}" alt="Agent" class="w-full h-full object-cover" />
  </div>
  {% endif %}

  <div class="flex justify-between items-start text-[#545d5a] {% if profile_picture %}pl-44{% else %}pl-10{% endif %} pr-10">
    <!-- Left: Agent Info -->
    <div class="relative -top-4">
      {% if agent_name %}
      <p class="text-5xl">{{ agent_name }}</p>
      {% endif %}
      {% if license_no %}
      <p class="text-3xl mt-[0%] font-normal opacity-80">{{ license_no }}</p>
      {% endif %}
    </div>

    <!-- Right: Contact Info -->
    <div class="relative -top-16 text-right">
      {% if phone %}
      <p class="text-5xl">{{ phone }}</p>
      {% endif %}
      {% if contact_email %}
      <p class="text-4xl mt-[3%] opacity-80">{{ contact_email }}</p>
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
      const scale = wrapper.offsetWidth / 1260; // base width of your design
      main.style.transform = `scale(${scale})`;
      main.style.transformOrigin = "top left"; // anchor scaling
    }
    window.addEventListener('resize', scaleDesign);
    window.addEventListener('load', scaleDesign);
  </script>
</body>
</html>"""
