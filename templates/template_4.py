TEMPLATE_4 = """<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>FlyGenie</title>
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap"
          rel="stylesheet"/>
    <script src="https://cdn.tailwindcss.com"></script>
  </head>
<body class="min-h-screen grid place-items-center bg-white" style="font-family: 'Poppins', sans-serif;">
  
  <!-- Wrapper scales with screen width -->
  <div id="wrapper" class="w-full max-w-[1275px] aspect-[1275/1650] relative overflow-hidden">
    <!-- Main design (fixed base size) -->
    <main id="design" class="absolute top-0 left-0 w-[1275px] h-[1650px] bg-white shadow-xl origin-top-left">
        
        <!-- Hero Section -->
 <div class="flex w-full h-1/2 gap-10">
  <!-- Left image -->
  {% if main_image %}
  <div class="{% if not sub_image_1 and not sub_image_2 and not sub_image_3 %}w-full{% else %}w-[70%]{% endif %} h-full">
    <img src="{{ main_image }}" alt="Property" class="w-full h-full object-cover"/>
  </div>
  {% endif %}

  <!-- Right column (sub images) -->
  {% if sub_image_1 or sub_image_2 or sub_image_3 %}
  <div class="{% if not main_image %}w-full{% else %}w-[30%]{% endif %} h-full flex flex-col gap-4">
    {% if sub_image_1 %}
    <div class="flex-1 overflow-hidden">
      <img src="{{ sub_image_1 }}" class="w-full h-full object-cover" alt="Interior view 1"/>
    </div>
    {% endif %}
    {% if sub_image_2 %}
    <div class="flex-1 overflow-hidden">
      <img src="{{ sub_image_2 }}" class="w-full h-full object-cover" alt="Interior view 2"/>
    </div>
    {% endif %}
    {% if sub_image_3 %}
    <div class="flex-1 overflow-hidden">
      <img src="{{ sub_image_3 }}" class="w-full h-full object-cover" alt="Interior view 3"/>
    </div>
    {% endif %}
  </div>
  {% endif %}
</div>


        <!-- Black ribbon -->
        <div class="bg-black w-full h-[11%] flex flex-col items-center justify-center px-8">
          <div class="flex items-center space-x-4 w-full justify-center">
            {% if cover_title %}
            <div class="text-white font-extrabold text-[5rem] whitespace-nowrap autofit flex-shrink-[2]" style="min-width: 0; max-width: 60%;">
              {{ cover_title }}
            </div>
            {% endif %}
            {% if property_price %}
            <div class="bg-red-600 w-2 h-[80px] flex-shrink-0"></div>
            <div class="text-white font-extrabold tracking-[0.05em] text-[6rem] autofit flex-shrink-[1]" style="min-width: 0; max-width: 35%;">
              {{ property_price }}
            </div>
            {% endif %}
          </div>
          {% if property_address %}
          <div class="mt-[1%] w-full px-4">
            <p class="text-white text-2xl tracking-[0.9em] font-bold leading-[1.2] text-center">
              {{ property_address }}
            </p>
          </div>
          {% endif %}
        </div>

        <!-- Description + Features -->
        <div class="w-full flex">
          <!-- Left: description + company info -->
          <div class="w-[80%] bg-white border-2 p-[5%]">
            {% if property_description %}
            <div>
              <h2 class="text-5xl font-extrabold text-[#23408f] leading-tight mb-[3%]">Description Title</h2>
              <p class="text-black text-[26px] mb-4 tracking-wide autofit" style="line-height: 1.4;">{{ property_description }}</p>
            </div>
            {% endif %}

            <!-- Company + Agent Info -->
            <div class="flex w-full items-start gap-10">
              <div class="w-2/3">
                {% if company_name %}
                <h3 class="text-3xl font-bold text-black mb-3 tracking-[0.1em] autofit">{{ company_name }}</h3>
                {% endif %}
                {% if agent_name %}
                <h3 class="text-3xl font-extrabold text-[#23408f] mb-2 tracking-[0.1em] autofit">{{ agent_name }}</h3>
                {% endif %}
                {% if license_no %}
                <p class="text-2xl font-bold text-gray-600 mb-3 tracking-[0.1em] autofit">Lic# {{ license_no }}</p>
                {% endif %}
                <div class="space-y-1">
                  {% if phone %}<p class="text-3xl font-extrabold text-black tracking-[0.1em] autofit">{{ phone }}</p>{% endif %}
                  {% if contact_email %}<p class="text-3xl font-extrabold text-black tracking-[0.1em] autofit">{{ contact_email }}</p>{% endif %}
                  {% if website_url %}<p class="text-3xl font-extrabold text-black tracking-[0.1em] autofit">{{ website_url }}</p>{% endif %}
                </div>
              </div>
              {% if profile_picture %}
              <div class="w-1/3">
                <figure class="w-full h-full ring-[6px] ring-black overflow-hidden">
                  <img class="w-full h-full object-cover" src="{{ profile_picture }}" alt="Agent"/>
                </figure>
              </div>
              {% endif %}
            </div>
          </div>

          <!-- Right: features -->
          <div class="w-[32%]">
            {% if features %}
            <div class="border-3 bg-[#23408f] h-[90%] p-8">
              <h2 class="text-4xl font-extrabold text-white leading-tight tracking-wide mb-[10%]">
                Bullet Features
              </h2>
              <div class="">
                <ul class="space-y-7 pl-8 list-disc marker:text-white break-inside-avoid">
                  {% for feature in features %}
                  <li class="text-white text-3xl tracking-wide whitespace-normal break-words autofit" style="line-height: 1.3;">{{ feature }}</li>
                  {% endfor %}
                </ul>
              </div>
            </div>
            {% endif %}
            <div class="h-[15%] bg-black"></div>
          </div>
        </div>
      </main>
    </div>

    <script>
      // Keep original scaling behavior
      function scaleDesign() {
        const wrapper = document.getElementById("wrapper");
        const design = document.getElementById("design");
        const scale = wrapper.offsetWidth / 1275;
        design.style.transform = `scale(${scale})`;
      }

      // Enhanced auto fit text for all elements with class "autofit"
      function fitAllText() {
        const elements = document.querySelectorAll(".autofit");
        elements.forEach(el => {
          if (!el.textContent.trim()) return;
          
          const style = window.getComputedStyle(el);
          const originalFontSize = parseFloat(style.fontSize);
          const minFontSize = 8;
          
          el.style.fontSize = `${originalFontSize}px`;
          let fontSize = originalFontSize;
          let iterations = 0;
          const maxIterations = 200;

          el.offsetHeight;

          while (iterations < maxIterations && fontSize > minFontSize) {
            const parentWidth = el.parentElement ? el.parentElement.clientWidth : el.clientWidth;
            const fitsWidth = el.scrollWidth <= parentWidth && el.scrollWidth <= el.clientWidth;
            const fitsHeight = el.scrollHeight <= el.clientHeight;
            
            if (fitsWidth && fitsHeight) break;
            
            fontSize -= 1;
            el.style.fontSize = fontSize + "px";
            iterations++;
            el.offsetHeight;
          }
          
          if (el.scrollWidth > el.clientWidth || el.scrollHeight > el.clientHeight) {
            el.style.fontSize = minFontSize + "px";
          }
        });
      }

      let resizeTimer;
      window.addEventListener("resize", () => {
        clearTimeout(resizeTimer);
        resizeTimer = setTimeout(() => {
          scaleDesign();
          fitAllText();
        }, 100);
      });

      window.addEventListener("load", () => {
        scaleDesign();
        setTimeout(fitAllText, 100);
      });
    </script>
  </body>
</html>"""
