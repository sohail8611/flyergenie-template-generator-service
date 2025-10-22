TEMPLATE_6 = """<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>FlyGenie</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap" rel="stylesheet">
  </head>
  <body class="h-screen grid place-items-center bg-white font-[Poppins,sans-serif]">
    <div class="w-[1275px] aspect-[1275/1650] relative overflow-hidden">
      <!-- Main stays fixed at design size -->
      <main class="relative bg-white shadow-xl overflow-hidden w-[1275px] h-[1650px] origin-top-left">

        <!-- Top bar -->
        {% if property_address %}
        <div class="w-full h-[3%] bg-[#23408f] flex items-center justify-center">
          <p class="text-white text-2xl tracking-[0.3em] font-bold leading-tight">{{ property_address }}</p>
        </div>
        {% endif %}

        <!-- Hero Section -->
        <div class="flex w-full h-[40%] relative">
          {% if main_image %}
          <img src="{{ main_image }}" alt="Property" class="w-full h-full object-cover"/>
          {% endif %}

          {% if cover_title or property_price %}
          <div class="absolute bottom-0 w-[60%] left-0 flex flex-col items-center gap-4 bg-black bg-opacity-50 p-4">

            {% if cover_title %}
            <div id="coverTitle"
                 class="text-white font-extrabold text-[96px] tracking-[0.05em] text-center leading-tight whitespace-nowrap max-w-full">
              {{ cover_title }}
            </div>
            {% endif %}

            {% if property_price %}
            <div id="priceField"
                 class="text-white text-[80px] font-extrabold text-center leading-tight px-2 max-w-full whitespace-nowrap">
              {{ property_price }}
            </div>
            {% endif %}
          </div>
          {% endif %}
        </div>

        <!-- Three images row -->
        <div class="flex mt-[3%] w-full gap-4">
          {% if sub_image_1 %}
          <div class="flex-1 h-[270px]">
            <img src="{{ sub_image_1 }}" alt="Image 1" class="w-full h-full object-cover"/>
          </div>
          {% endif %}
          {% if sub_image_2 %}
          <div class="flex-1 h-[270px]">
            <img src="{{ sub_image_2 }}" alt="Image 2" class="w-full h-full object-cover"/>
          </div>
          {% endif %}
          {% if sub_image_3 %}
          <div class="flex-1 h-[270px]">
            <img src="{{ sub_image_3 }}" alt="Image 3" class="w-full h-full object-cover"/>
          </div>
          {% endif %}
        </div>

        <!-- Description & Company Info -->
        <div class="w-full flex">
          <div class="w-full bg-white p-[5%]">
            {% if property_description %}
            <h2 class="text-5xl font-extrabold text-[#23408f] mb-[2%]">Description Title</h2>
            <p class="text-gray-800 text-[25px] leading-[1.2em]">{{ property_description }}</p>
            {% endif %}

            <!-- Bottom section -->
            <div class="flex absolute bottom-0 h-[24%] w-[1275px] items-start gap-20">

              <!-- Left Content -->
              <div class="w-[60%] flex h-[40%] justify-between">
                <div class="mt-[12%]">
                  {% if company_name %}
                  <h2 class="text-3xl font-bold text-[black] mb-[10%] tracking-[0.1em]">{{ company_name }}</h2>
                  {% endif %}

                  {% if agent_name %}
                  <h2 class="text-3xl font-extrabold text-[#23408f] mb-2 tracking-[0.1em]">{{ agent_name }}</h2>
                  {% endif %}

                  {% if license_no %}
                  <p class="text-2xl font-bold text-gray-600 mb-3 tracking-[0.1em]">{{ license_no }}</p>
                  {% endif %}

                  <div class="space-y-1">
                    {% if phone %}
                    <p class="text-3xl font-extrabold text-black tracking-[0.1em]">{{ phone }}</p>
                    {% endif %}
                    {% if contact_email %}
                    <p class="text-3xl text-black font-extrabold tracking-[0.1em]">{{ contact_email }}</p>
                    {% endif %}
                    {% if website_url %}
                    <p class="text-3xl text-black font-extrabold tracking-[0.1em]">{{ website_url }}</p>
                    {% endif %}
                  </div>
                </div>

                {% if profile_picture %}
                <div class="mt-[10%]">
                  <figure class="w-[200px] h-[270px] ring-[6px] ring-[#1a0306] overflow-hidden">
                    <img class="w-full h-full object-cover" src="{{ profile_picture }}" alt="Real Estate Agent"/>
                  </figure>
                </div>
                {% endif %}
              </div>

              <!-- Right Features -->
              {% if features %}
              <div class="w-[40%] h-[95%] mt-[2%] p-[3%] bg-[#58585a]">
                <h2 class="text-4xl font-extrabold text-white leading-tight tracking-wide mb-3">Bullet Features</h2>
                <div>
                  <ul class="space-y-1 pl-8 list-disc marker:text-white marker:font-extrabold marker:text-2xl break-inside-avoid">
                    {% for feature in features %}
                    <li class="text-white font-normal text-2xl leading-tight tracking-wide">{{ feature }}</li>
                    {% endfor %}
                  </ul>
                </div>
              </div>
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

      function autoScaleText(elementId, maxFontSizePx = 96, minFontSizePx = 24) {
        const el = document.getElementById(elementId);
        if (!el) return;
        const parentWidth = el.parentElement.offsetWidth;
        let fontSize = maxFontSizePx;
        el.style.fontSize = fontSize + 'px';
        el.style.whiteSpace = 'nowrap';

        while (el.scrollWidth > parentWidth && fontSize > minFontSizePx) {
          fontSize -= 2;
          el.style.fontSize = fontSize + 'px';
        }
      }

      function applyAutoScaling() {
        autoScaleText('coverTitle', 96, 32);
        autoScaleText('priceField', 80, 28);
      }

      window.addEventListener('resize', () => {
        scaleDesign();
        applyAutoScaling();
      });
      window.addEventListener('load', () => {
        scaleDesign();
        applyAutoScaling();
      });
    </script>
  </body>
</html>"""
