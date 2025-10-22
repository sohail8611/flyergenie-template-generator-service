TEMPLATE_17 = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Real Estate Flyer</title>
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
<body class="min-h-screen grid place-items-center font-[Poppins,sans-serif] bg-gray-200">

  <div id="wrapper" class="w-full max-w-[1275px] aspect-[1275/1650] flex flex-col relative">

    <!-- Main Content -->
    <main id="design" class="relative w-full flex-1 origin-top-left bg-[#69919e]">

      <!-- Header Bar -->
      <div class="px-12 py-6 text-[#2C3530] relative z-10">
        <div class="flex justify-between items-start">
          <div class="flex flex-col max-w-[40%]">
            {% if property_address %}
            <span class="text-4xl font-bold mb-2">Property Address</span>
            <p class="text-4xl font-normal break-words">{{ property_address }}</p>
            {% endif %}
          </div>
          {% if company_name %}
          <span class="text-4xl font-extrabold whitespace-nowrap">{{ company_name }}</span>
          {% endif %}
        </div>
      </div>
      
      <!-- Main Body -->
      <div class="flex h-[90%] z-10 relative flex-1 flex-col md:flex-row justify-between gap-8 px-6 mt-6">

        <!-- Left Column: Text -->
        <div class="w-[47%] flex flex-col mx-auto text-center gap-4">
          <div>
            {% if cover_title %}
            <p class="text-7xl tracking-[0.1em] mb-[2%] text-[#000000] font-extrabold">{{ cover_title }}</p>
            {% endif %}
            {% if property_price %}
            <p class="text-6xl tracking-[0.1em] text-white font-normal">{{ property_price }}</p>
            {% endif %}
          </div>

          {% if property_description %}
          <div class="flex flex-col mt-[10%] items-center justify-center text-center">
            <h2 class="font-bold text-5xl text-[#000000] mb-2">Description</h2>
            <p class="text-[32px] text-white leading-[1.5em]">{{ property_description }}</p>
          </div>
          {% endif %}

          {% if features %}
          <div class="flex flex-col text-center mt-[5%] gap-6">
            <h3 class="font-semibold text-5xl text-[#000000]">More Features</h3>
            {% for feature in features %}
            <p class="text-white text-4xl">{{ feature }}</p>
            {% endfor %}
          </div>
          {% endif %}
        </div>

        <!-- Right Column: Images -->
     <div class="flex-1 flex flex-col h-full bg-white justify-between relative z-10">

  {% if main_image %}
  <div
    class="
      {% if not sub_image_1 and not (sub_image_2 or sub_image_3) %}h-full
      {% elif not sub_image_1 %}h-[60%]
      {% else %}h-[40%]
      {% endif %}
    ">
    <img src="{{ main_image }}" alt="Main Image" class="w-full h-full object-cover border-8 border-white" />
  </div>
  {% endif %}

  {% if sub_image_1 %}
  <div class="h-[30%]">
    <img src="{{ sub_image_1 }}" alt="Sub Image 1" class="w-full h-full object-cover border-8 border-white" />
  </div>
  {% endif %}

  {% if sub_image_2 or sub_image_3 %}
  <div
    class="
      flex bg-white
      {% if not sub_image_1 %}h-[40%]{% else %}h-[30%]{% endif %}
    ">
    {% if sub_image_2 %}
    <div class="flex-1">
      <img src="{{ sub_image_2 }}" alt="Sub Image 2" class="w-full h-full object-cover border-8 border-white" />
    </div>
    {% endif %}
    {% if sub_image_3 %}
    <div class="flex-1">
      <img src="{{ sub_image_3 }}" alt="Sub Image 3" class="w-full h-full object-cover border-8 border-white" />
    </div>
    {% endif %}
  </div>
  {% endif %}
</div>

      </div>

      <!-- Bottom Wave -->
      <svg class="absolute bottom-0 left-0 w-full h-20 z-0" viewBox="0 0 1440 120" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="none">
        <path fill="#DCD8D0" d="M0,20 C980,20 1260,-120 1940,60 L1940,120 L0,120 Z"></path>
      </svg>
    </main>

    <!-- Footer -->
    {% if agent_name or phone or contact_email or website_url %}
    <div class="w-full bg-[#DCD8D0] px-8 py-0 flex justify-between items-center relative z-20">
      
      <!-- Left: Agent Info -->
      {% if profile_picture or agent_name or license_no %}
      <div class="flex items-center gap-6">
        {% if profile_picture %}
        <div class="w-44 h-44 rounded overflow-hidden flex-shrink-0">
          <img src="{{ profile_picture }}" alt="{{ agent_name }}" class="w-full h-full object-cover" />
        </div>
        {% endif %}
        <div>
          {% if agent_name %}<h3 class="text-5xl font-normal mb-2 text-gray-800">{{ agent_name }}</h3>{% endif %}
          {% if license_no %}<p class="text-5xl text-gray-600">{{ license_no }}</p>{% endif %}
        </div>
      </div>
      {% endif %}

      <!-- Right: Contact Info -->
      <div class="text-right space-y-1">
        {% if phone %}<p class="text-6xl font-normal text-gray-700">{{ phone }}</p>{% endif %}
        {% if contact_email %}<p class="text-4xl font-normal text-gray-600">{{ contact_email }}</p>{% endif %}
        {% if website_url %}<p class="text-4xl font-normal text-gray-600">{{ website_url }}</p>{% endif %}
      </div>
    </div>
    {% endif %}
  </div>

  <!-- Scaling Script -->
  <script>
    function scaleDesign() {
      const wrapper = document.getElementById('wrapper');
      const scale = wrapper.offsetWidth / 1275;
      wrapper.style.transform = `scale(${scale})`;
      wrapper.style.transformOrigin = 'top left';
    }
    window.addEventListener('resize', scaleDesign);
    window.addEventListener('load', scaleDesign);
  </script>

</body>
</html>
"""
