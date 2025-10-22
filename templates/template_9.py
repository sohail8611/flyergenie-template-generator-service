TEMPLATE_9="""<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Property For Sale</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link
      href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700;800&display=swap"
      rel="stylesheet"
    />
  </head>
  <body
    class="h-full flex items-center justify-center bg-white"
    style="font-family: 'Poppins', sans-serif"
  >
    <!-- Responsive Wrapper -->
    <div
      id="wrapper"
      class="w-full max-w-[1275px] aspect-[1275/1650] relative overflow-hidden"
    >
      <!-- Main Design -->
      <main
        id="design"
        class="absolute top-0 left-0 w-[1275px] h-[1650px] bg-white shadow-xl overflow-hidden origin-top-left"
      >
        <!-- Hero Section -->
        <div class="relative h-[45%] overflow-hidden">
          {% if main_image %}
          <div
            class="absolute inset-0 bg-cover bg-center"
            style="background-image: url('{{ main_image }}');"
          >
          {% else %}
          <div
            class="absolute inset-0 bg-cover bg-center"
            style="background-image: url('https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?w=1600&q=80');"
          >
          {% endif %}
            <div class="absolute inset-0 bg-gradient-to-b from-black/30 to-transparent"></div>

            {% if cover_title %}
            <div class="relative z-10 pt-16 pl-12">
              <h1 class="text-white text-[120px] font-bold tracking-wider leading-none drop-shadow-lg">
                {{ cover_title }}
              </h1>
            </div>
            {% endif %}

            <div
              class="absolute top-0 right-[8%] w-[15%] h-[35%] bg-[white] bg-opacity-50"
            ></div>
          </div>

          <!-- Bottom Curve Section -->
          <div class="absolute bottom-0 left-0 right-0 h-[300px]">
            <svg
              class="absolute bottom-0 left-0 right-0 h-[300px]"
              viewBox="0 0 1275 200"
              preserveAspectRatio="none"
            >
              <path
                d="M0,0 
                  Q437.5,160 1275,0 
                  L1275,200 L0,200 Z"
                fill="#1e3a8a"
                stroke="#ffffff"
                stroke-width="6"
              />
              <g transform="translate(1200,0) rotate(-10.8)">
                <polygon points="0,0 200,0 200,200 0,200" fill="#9ca3af" />
              </g>
            </svg>

            <div
              class="absolute inset-0 bottom-0 flex justify-center items-center px-12 text-white"
            >
              {% if property_address %}
              <div class="text-[28px] tracking-wide font-light">
                {{ property_address }}
              </div>
              {% endif %}
              
              {% if property_address and property_price %}
              <div class="border-l-8 border-white h-12 mx-8"></div>
              {% endif %}

              {% if property_price %}
              <div class="text-[60px] font-bold leading-none">
                {{ property_price }}
              </div>
              {% endif %}
            </div>
          </div>
        </div>

        <!-- Red Accent Line -->
        <div
          class="h-[15px] bg-gradient-to-r mt-[0.5%] from-red-400 via-gray-900 to-red-500"
        ></div>

        <!-- Content Section -->
        <div class="flex gap-0 px-0 w-[100%] py-12">
          <!-- Left Column -->
          <div class="flex flex-col gap-6 w-[60%]">
            <div class="flex gap-4 pl-6">
              <div class="flex flex-col gap-4 w-1/2">
                {% if sub_image_1 %}
                <img
                  src="{{ sub_image_1 }}"
                  alt="Interior 1"
                  class="w-full h-[240px] object-cover"
                />
                {% endif %}
                {% if sub_image_2 %}
                <img
                  src="{{ sub_image_2 }}"
                  alt="Interior 2"
                  class="w-full h-[240px] object-cover"
                />
                {% endif %}
              </div>

              <div class="w-1/2">
                {% if sub_image_3 %}
                <img
                  src="{{ sub_image_3 }}"
                  alt="Interior 3"
                  class="w-full h-[496px] object-cover"
                />
                {% endif %}
              </div>
            </div>

            <!-- Agent Info -->
            <div class="flex gap-4 items-start pt-2 pl-6">
              <div class="flex-1">
                {% if company_name %}
                <div class="text-[#2b4c9f] font-semibold text-[20px] mb-2">
                  {{ company_name }}
                </div>
                {% endif %}

                {% if agent_name %}
                <div class="text-[42px] font-bold text-gray-900 leading-tight">
                  {{ agent_name }}
                </div>
                {% endif %}

                {% if license_no %}
                <div class="text-gray-800 text-xl mt-1">{{ license_no }}</div>
                {% endif %}

                <div
                  class="absolute left-0 mt-[3.5%] w-[45%] h-[15px] bg-gradient-to-r from-[#1e3a8a] via-gray-600 to-gray-700"
                ></div>
              </div>

              {% if profile_picture %}
              <div
                class="relative w-full max-w-[180px] h-[180px] flex-shrink-0"
              >
                <img
                  src="{{ profile_picture }}"
                  alt="Agent"
                  class="w-full h-full object-cover rounded-sm"
                />
              </div>
              {% endif %}
            </div>
          </div>

          <!-- Right Column -->
          <div class="flex w-[50%] flex-col flex-1 relative">
            {% if property_description %}
            <h2
              class="text-[42px] px-12 font-bold text-gray-900 mb-3 leading-tight"
            >
              Description Title
            </h2>
            <p class="text-gray-800 px-12 text-xl mb-8">
              {{ property_description }}
            </p>
            {% endif %}

            {% if features %}
            <h3 class="text-[36px] px-12 font-bold text-gray-900 mb-3">
              Bullet Features
            </h3>
            <ul
              class="list-disc list-inside px-12 flex flex-col gap-1 mb-8 marker:text-black marker:font-bold"
            >
              {% for feature in features %}
              <li class="text-2xl">
                <span class="text-black">{{ feature }}</span>
              </li>
              {% endfor %}
            </ul>
            {% endif %}

            {% if website_url %}
            <div class="text-[#2b4c9f] px-12 font-semibold text-[22px]">
              {{ website_url }}
            </div>
            {% endif %}

            <div
              class="absolute px-6 left-2 right-0 bottom-0 h-[15px] bg-gradient-to-r from-gray-800 via-gray-600 to-[#1e3a8a]"
            ></div>
          </div>
        </div>

        <!-- Footer -->
        {% if phone or contact_email %}
        <div
          class="absolute bottom-0 left-0 right-0 bg-[#1e3a8a] text-white py-10 flex justify-center"
        >
          <div
            class="w-[80%] flex justify-between items-center text-[32px] font-semibold"
          >
            {% if phone %}
            <div>{{ phone }}</div>
            {% endif %}
            {% if contact_email %}
            <div>{{ contact_email }}</div>
            {% endif %}
          </div>
        </div>
        {% endif %}
      </main>
    </div>

    <script>
      function scaleDesign() {
        const wrapper = document.getElementById("wrapper");
        const design = document.getElementById("design");
        const scale = wrapper.offsetWidth / 1275;
        design.style.transform = `scale(${scale})`;
      }

      window.addEventListener("resize", scaleDesign);
      window.addEventListener("load", scaleDesign);
      scaleDesign();
    </script>
  </body>
</html>



"""