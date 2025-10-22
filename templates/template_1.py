TEMPLATE_1  = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>FlyGenie - Scalable</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap" rel="stylesheet">
</head>
<body class="h-screen grid place-items-center bg-white font-[Poppins,sans-serif]">
  <div class="w-[1275px] aspect-[1275/1650] relative overflow-hidden">
    <!-- Main stays fixed at design size -->
    <main class="relative bg-white shadow-xl overflow-hidden w-[1275px] h-[1650px] origin-top-left">

      <!-- Hero Section -->
      <section class="relative w-full h-[660px] overflow-hidden">
        {% if main_image %}
        <img src="{{ main_image }}" alt="Property" class="w-full h-full object-cover">
        {% endif %}
        <div class="absolute bottom-0 left-0 w-full h-60 bg-gradient-to-t from-white/90 via-white/50 to-transparent"></div>
      </section>

      <!-- Right Ribbon -->
      <aside class="absolute top-0 right-10 bg-[#304684]/90 w-[290px] h-[90%] flex flex-col rounded-b-full">
        <div class="relative flex flex-col items-center h-full pt-16 pb-8">

          <!-- Top Section -->
          <div class="flex flex-col justify-evenly items-center text-center px-4 w-full h-[87%] pt-[4%]">
            {% if cover_title %}
            <h1 class="text-5xl text-white leading-tight text-center font-extrabold mb-4 tracking-wider">{{ cover_title }}</h1>
            {% endif %}

            {% if property_price %}
            <div class="flex flex-col justify-center items-center gap-32">
              <p class="text-white text-5xl font-extrabold break-all">{{ property_price }}</p>
              <div class="w-[100px] h-[8px] bg-white rounded-full"></div>
            </div>
            {% endif %}

            {% if property_address %}
            <p class="text-white text-3xl font-extrabold leading-[1.4]">{{ property_address }}</p>
            {% endif %}

            {% if profile_picture %}
            <div class="avatar-wrapper">
              <figure class="w-[200px] h-[200px] overflow-hidden rounded-full ring-[7px] ring-[#d2232a]">
                <img class="w-full h-full object-cover rounded-full"
                     src="{{ profile_picture }}" alt="Avatar" />
              </figure>
            </div>
            {% endif %}
          </div>

          <!-- Bottom Section -->
          {% if agent_name or phone %}
          <div class="absolute bottom-0 w-full h-[350px]">
            <div class="relative w-full h-full overflow-hidden rounded-b-full">
              <svg viewBox="0 0 270 260" preserveAspectRatio="none" class="absolute bottom-0 w-full h-full">
                <path d="M0,0 C90,80 180,80 270,0 V260 H0 Z" fill="#d2232a"/>
              </svg>
            </div>
            <div class="absolute inset-0 flex flex-col justify-center items-center z-10 gap-y-4 text-center px-4">
              {% if agent_name %}
              <h3 class="text-white text-4xl font-extrabold break-words">{{ agent_name }}</h3>
              {% endif %}
              
              {% if license_no %}
              <p class="text-white text-lg">{{ license_no }}</p>
              {% endif %}
              
              {% if phone %}
              <p class="text-white text-2xl font-bold">{{ phone }}</p>
              {% endif %}
            </div>
          </div>
          {% endif %}
        </div>
      </aside>

      <!-- Description + SubImage2 Container -->
      <div 
        class="absolute 
               {% if sub_image_1 %} top-[51%] {% else %} top-[43%] {% endif %}
               left-5 flex gap-16 w-[70%] px-8 items-start">
        
        {% if property_description %}
        <section class="flex-1">
          <h2 class="text-5xl font-extrabold text-[#23408f] mb-6">Description</h2>
          <p class="text-gray-700 text-[24px] leading-[1.4] font-semibold tracking-wide break-words">{{ property_description }}</p>
        </section>
        {% endif %}

        {% if sub_image_2 %}
        <figure class="flex-shrink-0 -mt-[10%] w-[340px] h-[340px] overflow-hidden rounded-full ring-[8px] ring-[#d2232a]">
          <img class="w-full h-full object-cover rounded-full" 
               src="{{ sub_image_2 }}" alt="Property overview"/>
        </figure>
        {% endif %}
      </div>

      <!-- Bullet Features -->
      {% if features %}
      <section 
        class="absolute 
               {% if sub_image_1 %} bottom-[1%] {% else %} bottom-[8%] {% endif %}
               p-3 w-[36%] h-[400px] flex flex-col justify-start overflow-hidden 
               {% if sub_image_3 %} left-[37%] {% else %} left-[5%] {% endif %}">
        
        <h2 class="text-5xl font-extrabold text-[#23408f] leading-tight tracking-wide mb-[6%]">
          Bullet Features
        </h2>
        <div>
          <ul class="space-y-3 pl-2">
            {% for feature in features %}
            <li class="flex items-start text-black font-normal text-2xl">
              <span class="inline-block w-4 h-4 min-w-[1rem] min-h-[1rem] rounded-full bg-black mt-1.5 mr-3 flex-shrink-0"></span>
              <span class="flex-1">{{ feature }}</span>
            </li>
            {% endfor %}
          </ul>
        </div>
      </section>
      {% endif %}

      <!-- Sub Images -->
      {% if sub_image_1 %}
      <figure class="absolute top-[470px] left-10 w-[340px] h-[340px] overflow-hidden rounded-full ring-[8px] ring-[#23408f]">
        <img class="w-full h-full object-cover rounded-full" src="{{ sub_image_1 }}" alt="Interior view 1"/>
      </figure>
      {% endif %}

      {% if sub_image_3 %}
      <figure 
        class="absolute 
               {% if sub_image_1 %} bottom-[5%] {% else %} bottom-[12%] {% endif %}
               left-[100px] w-[340px] h-[340px] overflow-hidden rounded-full ring-[8px] ring-[#23408f]">
        <img class="w-full h-full object-cover rounded-full" src="{{ sub_image_3 }}" alt="Interior view 2"/>
      </figure>
      {% endif %}

      <!-- Footer -->
      <footer class="absolute flex flex-col justify-end items-center right-10 bottom-[42px] text-center">
        {% if company_name %}
        <h2 class="text-3xl font-extrabold text-[#23408f] leading-tight mb-4 tracking-wider">{{ company_name }}</h2>
        {% endif %}
        <address class="not-italic">
          {% if contact_email %}
          <p class="text-2xl font-extrabold text-black leading-tight mb-1 block tracking-wider">{{ contact_email }}</p>
          {% endif %}
          
          {% if website_url %}
          <p class="text-2xl font-extrabold text-black leading-tight mb-1 block tracking-wider">{{ website_url }}</p>
          {% endif %}
        </address>
      </footer>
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
</html>
"""