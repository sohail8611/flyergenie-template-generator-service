
TEMPLATE_8 = """<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Open House Flyer</title>

    <!-- Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&display=swap"
      rel="stylesheet"
    />

    <!-- Tailwind CSS -->
    <script src="https://cdn.tailwindcss.com"></script>
  </head>

  <body class="h-screen grid place-items-center bg-white font-[Poppins,sans-serif]">
    <div id="wrapper" class="w-[1275px] aspect-[1275/1650] relative overflow-hidden">
      <main id="design" class="relative bg-white shadow-xl overflow-hidden w-[1275px] h-[1650px] origin-top-left">
        
        <!-- Header -->
        {% if property_address %}
        <div class="w-full bg-[#23408f] py-3 flex items-center justify-center">
          <p class="text-white text-3xl tracking-[0.4em] font-semibold overflow-hidden whitespace-nowrap" data-max-size="26">
            {{ property_address }}
          </p>
        </div>
        {% endif %}

        <!-- Hero Section -->
        <div class="relative w-full h-[48%]">
          {% if main_image %}
          <img src="{{ main_image }}" alt="Property" class="w-full h-full object-cover" />
          {% endif %}
        </div>

        <!-- Info Box -->
        <aside class="absolute top-[30.4%] right-10 w-[42%] h-[65%] bg-[#58585a] text-white z-20 p-8 overflow-hidden">

          {% if cover_title %}
          <h2 class="uppercase font-extrabold text-7xl overflow-hidden whitespace-nowrap" data-max-size="54">
            {{ cover_title }}
          </h2>
          {% endif %}

          {% if property_price %}
          <p class="mt-8 font-extrabold text-5xl tracking-[0.1em]  whitespace-nowrap" data-max-size="50">
            {{ property_price }}
          </p>
          {% endif %}

          {% if property_description %}
          <h3 class="mt-6 mb-6 font-extrabold text-4xl">Description Title</h3>
          <p class="text-3xl leading-7 overflow-hidden" data-max-size="26">
            {{ property_description }}
          </p>
          {% endif %}

          {% if features %}
          <h3 class="mt-6 font-extrabold mb-6 text-4xl">Bullet Features</h3>
          <ul class="space-y-1 list-disc list-inside">
            {% for feature in features %}
            <li class="text-3xl overflow-hidden whitespace-nowrap" data-max-size="26">{{ feature }}</li>
            {% endfor %}
          </ul>
          {% endif %}

          <!-- Agent Info -->
          <div class="flex mt-2 items-center justify-between gap-2">
            <div>
              {% if company_name %}
              <p class="font-extrabold text-3xl mb-2 overflow-hidden whitespace-nowrap" data-max-size="36">{{ company_name }}</p>
              {% endif %}
              {% if agent_name %}
              <p class="font-extrabold text-4xl mb-1 overflow-hidden whitespace-nowrap" data-max-size="48">{{ agent_name }}</p>
              {% endif %}
              {% if license_no %}
              <p class="text-xl leading-none mt-1">{{ license_no }}</p>
              {% endif %}
              {% if phone %}
              <p class="font-extrabold text-3xl mt-4 overflow-hidden whitespace-nowrap" data-max-size="36">{{ phone }}</p>
              {% endif %}
            </div>

            {% if profile_picture %}
            <img src="{{ profile_picture }}" class="w-[180px] h-[200px] object-cover ring-[6px] ring-white" alt="Agent" />
            {% endif %}
          </div>
        </aside>

        <!-- Interior Images -->
        <section class="p-[60px] pt-10 pb-20">
          <div class="flex flex-col w-[52%]">
            {% if sub_image_1 %}
            <div class="mb-5">
              <img src="{{ sub_image_1 }}" alt="Interior main" class="w-full h-[360px] object-cover" />
            </div>
            {% endif %}

            {% if sub_image_2 or sub_image_3 %}
            <div class="flex">
              {% if sub_image_2 and sub_image_3 %}
              <div class="w-1/2 pr-3">
                <img src="{{ sub_image_2 }}" alt="Interior 1" class="w-full h-[260px] object-cover" />
              </div>
              <div class="w-1/2 pl-3">
                <img src="{{ sub_image_3 }}" alt="Interior 2" class="w-full h-[260px] object-cover" />
              </div>
              {% elif sub_image_2 %}
              <div class="w-full">
                <img src="{{ sub_image_2 }}" alt="Interior 1" class="w-full h-[260px] object-cover" />
              </div>
              {% elif sub_image_3 %}
              <div class="w-full">
                <img src="{{ sub_image_3 }}" alt="Interior 2" class="w-full h-[260px] object-cover" />
              </div>
              {% endif %}
            </div>
            {% endif %}
          </div>
        </section>

        <!-- Footer -->
        <div class="absolute bg-[#c7372b] bottom-0 left-0 w-full flex text-white  text-3xl">
          {% if website_url and contact_email %}
          <div class="bg-[#c7372b] w-[55%] py-5 grid place-items-center overflow-hidden whitespace-nowrap" data-max-size="36">
            CALL NOW
          </div>
          <div class="bg-[#23408f] w-[42%] py-5 grid place-items-center overflow-hidden whitespace-nowrap" data-max-size="36">
            {{ contact_email }}
          </div>
          {% elif website_url %}
          <div class="bg-[#c7372b] w-full py-5 grid place-items-center overflow-hidden whitespace-nowrap" data-max-size="36">
            CALL NOW 
          </div>
          {% elif contact_email %}
          <div class="bg-[#c7372b] w-full py-5 grid place-items-center overflow-hidden whitespace-nowrap" data-max-size="36">
            {{ contact_email }}
          </div>
          {% endif %}
        </div>
      </main>
    </div>

    <script>
      // Dynamically shrink overflowing text
      function autoShrinkText() {
        const elements = document.querySelectorAll("[data-max-size]");
        elements.forEach(el => {
          const maxSize = parseFloat(el.getAttribute("data-max-size"));
          let size = maxSize;
          el.style.fontSize = size + "px";
          const parentWidth = el.parentElement.clientWidth;

          while (el.scrollWidth > parentWidth && size > 10) {
            size -= 1;
            el.style.fontSize = size + "px";
          }
        });
      }

      // Scale entire flyer
      function scaleDesign() {
        const wrapper = document.getElementById("wrapper");
        const design = document.getElementById("design");
        const scale = wrapper.offsetWidth / 1275;
        design.style.transform = `scale(${scale})`;
      }

      window.addEventListener("load", () => {
        scaleDesign();
        autoShrinkText();
      });
      window.addEventListener("resize", () => {
        scaleDesign();
        autoShrinkText();
      });
    </script>
  </body>
</html>"""
