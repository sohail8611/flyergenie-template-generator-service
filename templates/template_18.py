TEMPLATE_18="""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>Real Estate Flyer — Full Width Cloud Background</title>
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <!-- Google Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap" rel="stylesheet">
  <!-- Tailwind CDN -->
  <script src="https://cdn.tailwindcss.com"></script>
  <style>
    #design { transform-origin: top left; }
  </style>
</head>
<body class="min-h-screen bg-gray-200 font-[Poppins,sans-serif] flex items-center justify-center">

  <div id="wrapper" class="w-full max-w-[1275px] aspect-[1275/1650] relative">
    <!-- Flyer main canvas -->
    <main id="design" class="relative w-[1275px] h-[1650px] bg-[#343a46] overflow-hidden">

      <!-- Header -->
      <div class="px-10 pt-10 text-[#e0dcd5]">
        <div class="flex justify-between items-start">
          <div class="max-w-[55%]">
            {% if property_address %}
            <div class="text-4xl font-bold">Property Address</div>
            <div class="text-3xl w-[80%] mt-2">{{ property_address }}</div>
            {% endif %}
          </div>
          {% if company_name %}
          <div class="text-4xl font-semibold mt-2">{{ company_name }}</div>
          {% endif %}
        </div>
      </div>

      <!-- Image strip -->
      <div class="relative mt-6 h-[450px] w-full">
        {% if main_image %}
        <div class="absolute left-0 top-0 w-[65%] h-full">
          <img src="{{ main_image }}" class="w-full h-full object-cover border-8 border-white"/>
        </div>
        {% endif %}
        {% if sub_image_1 %}
        <div class="absolute right-0 top-20 w-[44%] h-[75%]">
          <img src="{{ sub_image_1 }}" class="w-full h-full object-cover border-8 border-white"/>
        </div>
        {% endif %}
      </div>

      <!-- Price -->
      {% if cover_title or property_price %}
      <div class="w-full relative top-[20px] text-center text-[#e0dcd5]">
        {% if cover_title %}
        <span class="text-6xl font-extrabold tracking-wide mr-6">{{ cover_title }}</span>
        {% endif %}
        {% if property_price %}
        <span class="text-6xl font-medium">{{ property_price }}</span>
        {% endif %}
      </div>
      {% endif %}

      <!-- Full-width cloud background -->
      <div class="absolute top-[600px] left-0 w-full h-[1100px]">
        <svg viewBox="0 0 1255 940" preserveAspectRatio="none" 
             class="absolute w-full h-full" style="z-index: 2;">
          <path d="M0 220 C160 170 360 165 520 185 C820 100 1100 90 1265 130 L1275 900 L0 900 Z" fill="#dbcebd"/>
        </svg>
        <svg viewBox="0 0 1255 940" preserveAspectRatio="none" 
             class="absolute w-full h-full" style="z-index: 2;">
          <path d="M0 220 C160 170 360 165 520 185 C820 100 1100 90 1265 130 L1275 900 L0 900 Z" fill="#dbcebd" stroke="#a89688" stroke-width="5"/>
        </svg>
      </div>

      <!-- Content area on cloud background -->
      <div class="absolute top-[820px] left-0 w-full px-16 text-[#343a46] flex flex-col justify-between h-[850px]" style="z-index: 3;">
        
        <!-- Top section with circular image and description -->
        <div>
          <div class="flex items-start gap-8">
            {% if sub_image_2 %}
            <div class="relative w-[40%] pt-[40%] rounded-full overflow-hidden border-8 border-black hidden md:block">
              <img src="{{ sub_image_2 }}" class="absolute inset-0 w-full h-full object-cover" />
            </div>
            {% endif %}
            
            {% if property_description %}
            <div class="flex-1 pt-0 relative -top-12 text-right flex flex-col items-end">
              <h2 class="text-5xl font-bold text-[#3b3a3a] mb-2 w-full">DESCRIPTION</h2>
              <p class="text-3xl w-[100%] text-[#343a46]/70 leading-tight mb-8">{{ property_description }}</p>
              
              <!-- Features (moved inside description container) -->
              {% if features %}
              <div class="mt-4 w-full">
                <h3 class="text-5xl font-bold mb-2 text-[#3b3a3a] tracking-wide">MORE FEATURES</h3>
                <div class="text-4xl text-[#343a46]/70 space-y-2">
                  {% for feature in features %}
                  <div><span class="font-normal">{{ feature }}</span></div>
                  {% endfor %}
                </div>
              </div>
              {% endif %}
            </div>
            {% endif %}
          </div>

          <!-- Footer -->
          {% if agent_name or profile_picture or phone or license_no or contact_email or website_url %}
          <div class="flex justify-between items-end w-full mt-[2%] -mb-16 relative -top-14">
            
            <!-- Agent -->
            {% if agent_name or profile_picture %}
            <div class="">
              <div class="flex items-end space-x-4">
                {% if profile_picture %}
                <img src="{{ profile_picture }}" class="w-44 h-44 object-cover flex-shrink-0"/>
                {% endif %}
                <div>
                  {% if agent_name %}
                  <h4 class="text-5xl font-normal tracking-[0.1em]">{{ agent_name }}</h4>
                  {% endif %}
                  {% if license_no %}
                  <p class="text-3xl text-[#343a46]/70">{{ license_no }}</p>
                  {% endif %}
                </div>
              </div>
            </div>
            {% endif %}
          
            <!-- Contact -->
            {% if phone or contact_email or website_url %}
            <div class="text-[#343a46]/70 text-right">
              {% if phone %}
              <p class="text-5xl font-normal">{{ phone }}</p>
              {% endif %}
              {% if contact_email %}
              <p class="text-3xl font-normal">{{ contact_email }}</p>
              {% endif %}
              {% if website_url %}
              <p class="text-3xl font-normal">{{ website_url }}</p>
              {% endif %}
            </div>
            {% endif %}
          </div>
          {% endif %}
        </div>
      </div>
    </main>
  </div>

  <!-- Scaling -->
  <script>
    function scaleDesign() {
      const wrapper = document.querySelector('[class*="aspect-"]');
      const main = wrapper.querySelector('#design');
      const scale = wrapper.offsetWidth / 1275;
      main.style.transform = `scale(${scale})`;
    }
    window.addEventListener('resize', scaleDesign);
    window.addEventListener('load', scaleDesign);
  </script>
</body>
</html>


"""