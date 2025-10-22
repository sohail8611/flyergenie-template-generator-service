TEMPLATE_13 = """<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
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
  <body
    class="min-h-screen grid place-items-center bg-[#ffffff]"
    style="font-family: 'Poppins', sans-serif"
  >
    <!-- Wrapper -->
    <div id="wrapper" class="w-full max-w-[1275px] aspect-[1275/1650] relative overflow-hidden">
      <!-- Main Container -->
      <main
        id="design"
        class="absolute top-0 left-0 w-[1275px] h-[1650px] bg-[#e3ded4] overflow-hidden shadow-xl origin-top-left"
      >

        <!-- Header Section -->
        <div class="flex h-[35%] relative">
          <!-- Left -->
          <div class="flex flex-col w-[38%] justify-between px-6 py-6">
            <div>
              {% if property_address %}
              <p class="font-semibold text-3xl text-[#343a46]">Property Address</p>
              <p class="text-[#343a46]/80 mt-[5%] text-3xl font-normal">{{ property_address }}</p>
              {% endif %}
            </div>
            <div>
              {% if cover_title or property_price %}
              <div>
                {% if cover_title %}
                <p class="text-6xl tracking-[0.1em] text-[#343a46] font-semibold">
                  {{ cover_title }}
                </p>
                {% endif %}
                {% if property_price %}
                <p class="text-6xl text-[#343a46] font-normal">{{ property_price }}</p>
                {% endif %}
              </div>
              {% endif %}
            </div>
          </div>

          <!-- Hero Image -->
          <div class="w-full h-full bg-gray-200 relative">
            {% if main_image %}
            <img
              src="{{ main_image }}"
              alt="House"
              class="w-full h-full object-cover"
            />
            {% endif %}
            {% if company_name %}
            <h1 class="absolute top-6 right-8 text-4xl font-extrabold text-[#343a46] px-3 py-1">
              {{ company_name }}
            </h1>
            {% endif %}
          </div>
        </div>

        <!-- Description + Features -->
        <div class="relative flex h-[30%] px-12 py-6 bg-[#343a46] text-white">
          <!-- Description -->
          {% if property_description %}
          <div class="w-[65%] pr-8 flex items-center justify-center flex-col text-center">
            <h2 class="font-bold text-5xl text-[#e3ded4] mb-2">DESCRIPTION TITLE</h2>
            <p class="text-[34px] text-[#e3ded4] leading-[1.7em]">
              {{ property_description }}
            </p>
          </div>
          {% endif %}

          <!-- Features -->
          {% if features %}
          <div class="absolute right-0 top-1/2 -translate-y-1/2 w-[35%] h-[80%] bg-[#e3ded4] p-4 rounded-l-[50px] flex flex-col text-center gap-2">
            <h3 class="font-semibold text-6xl text-[#343a46]">MORE FEATURES</h3>
            {% for feature in features %}
            <p class="text-[#343a46]/80 text-3xl">{{ feature }}</p>
            {% endfor %}
          </div>
          {% endif %}
        </div>

        <!-- Image Grid -->
       {% if sub_image_1 or sub_image_2 or sub_image_3 %}
<div class="flex gap-8 px-12 py-8 h-[25%] bg-[#fffaed]">
  {% if sub_image_1 %}
  <div class="flex-1">
    <img src="{{ sub_image_1 }}" alt="Interior 1" class="w-full h-full object-cover" />
  </div>
  {% endif %}
  {% if sub_image_2 %}
  <div class="flex-1">
    <img src="{{ sub_image_2 }}" alt="Interior 2" class="w-full h-full object-cover" />
  </div>
  {% endif %}
  {% if sub_image_3 %}
  <div class="flex-1">
    <img src="{{ sub_image_3 }}" alt="Interior 3" class="w-full h-full object-cover" />
  </div>
  {% endif %}
</div>
{% endif %}


        <!-- Footer -->
<div class="flex justify-between items-center bg-[#fffaed] h-[10%] px-12 py-6">
  <!-- Left section -->
  <div class="flex items-end space-x-4">
    {% if profile_picture %}
    <img src="{{ profile_picture }}" alt="Agent" class="w-[18%] h-[90%] object-cover" />
    {% endif %}
    <div class="flex flex-col justify-end">
      {% if agent_name %}
      <p class="text-5xl mb-2 font-normal text-[#343a46]">{{ agent_name }}</p>
      {% endif %}
      {% if license_no %}
      <p class="text-3xl text-[#343a46]">License Number: {{ license_no }}</p>
      {% endif %}
    </div>
  </div>

  <!-- Right section -->
  <div class="text-right max-w-[50%] self-end">
    {% if phone %}
    <p class="text-[#343a46] mb-[5%] text-5xl whitespace-nowrap">{{ phone }}</p>
    {% endif %}
    {% if contact_email %}
    <p class="text-[#343a46] text-3xl truncate">{{ contact_email }}</p>
    {% endif %}
    {% if website_url %}
    <p class="text-[#343a46] text-3xl truncate">{{ website_url }}</p>
    {% endif %}
  </div>
</div>


      </main>
    </div>

    <!-- Scaling Script -->
    <script>
      function scaleDesign() {
        const wrapper = document.getElementById("wrapper");
        const design = document.getElementById("design");
        const scale = wrapper.offsetWidth / 1275;
        design.style.transform = `scale(${scale})`;
      }
      window.addEventListener("resize", scaleDesign);
      window.addEventListener("load", scaleDesign);
    </script>
  </body>
</html>"""
