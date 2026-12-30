# -*- coding: utf-8 -*-
"""
老站（opoyon-tech.com，凡科）迁移过来的内容数据。

三块：
  PARTNER_BRANDS   /Partnered-Brands-and-Products/ 里的 5 个代理品牌
  BRAND_WALL       /en/manufacturer/ 里的 37 个品牌 logo 墙
  PRODUCT_GROUPS   /en/h-col-105.html 里的 4 组 22 个类目图

图片资源：
  assets/img/brands/<slug>.png          品牌 logo（300x150 左右，透明底）
  assets/img/product-groups/<slug>.png  类目图（300x300）
  assets/video/workshop.mp4             车间/质检视频（老站 manufacturer 页 banner）
"""

# ---------------------------------------------------------------- 代理品牌
# href 为空 = 老站原本就没有链接，不编造
PARTNER_BRANDS = [
    {
        "name": "KRN SEMI",
        "slug": "krn-semi",
        "tag": "Diodes · ESD protection · MOSFETs · Power management",
        "intro": ("Specialising in SMD diodes, ESD protection diodes, small and medium power "
                  "transistors, MOSFETs, power inductors and power management ICs, produced across "
                  "a range of series."),
        "application": ("Home appliances, green lighting, IT and digital products, automotive "
                        "electronics, industrial control."),
        "href": "https://krnsemi.com",
        "link_label": "Visit website",
        "note": "Authorized brand",
        "products_href": "krn-semi/",
    },
    {
        "name": "OPOYOCONN",
        "slug": "opoyoconn",
        "tag": "Connectors",
        "intro": "High-quality connectors supplied to OEM and ODM programmes.",
        "application": ("Consumer, enterprise, industrial and automotive applications."),
        "href": "https://www.opoyoconn.com",
        "link_label": "Visit website",
        "note": "Authorized brand",
        "products_href": "opoyoconn/",
    },
    {
        "name": "KRODOSEN",
        "slug": "krodosen",
        "tag": "IC design · LED optoelectronics · Automotive connectors",
        "intro": ("IC design, manufacturing and sales for consumer and industrial electronics, "
                  "plus LED optoelectronic devices and automotive connectors."),
        "application": ("Automotive electronics, computing and communications, industrial "
                        "applications, new energy, consumer electronics."),
        "href": "https://www.krodosen.com",
        "link_label": "Visit website",
        "note": "Authorized brand",
    },
    {
        "name": "CAYEE",
        "slug": "cayee",
        "tag": "MLCC — chip ceramic capacitors",
        "intro": "Selection and supply of chip ceramic capacitors (MLCC) across common case sizes.",
        "application": ("Automotive electronics, computing and communications, industrial "
                        "applications, new energy, consumer electronics."),
        "href": "https://www.renhecayee-tech.com",
        "link_label": "Visit website",
        "note": "Authorized brand",
    },
    {
        "name": "OKAYLIGHT",
        "slug": "okaylight",
        "tag": "LED optoelectronic semiconductors",
        "intro": ("An enterprise whose main business model is the design of LED optoelectronic "
                  "semiconductor devices."),
        "application": ("Automotive electronics, computing and communications, industrial "
                        "applications, new energy, consumer electronics."),
        "href": "https://www.okaylightled.com",
        "link_label": "Visit website",
        "note": "Authorized brand",
    },
]

# ---------------------------------------------------------------- 品牌 logo 墙
# file    : assets/img/brands/ 下的文件名
# brand   : /manufacturer/{brand}.html 的 slug；空字符串表示新站没有对应品牌页
# alt     : 沿用老站的 SEO 描述（原本每个 logo 都带一句品类说明，直接继承）
BRAND_WALL = [
    ("texas-instruments.png", "ti-", "Texas Instruments",
     "Integrated circuits and semiconductor components for industrial, automotive and consumer designs"),
    ("stmicroelectronics.png", "st", "STMicroelectronics",
     "Semiconductor products including integrated circuits, sensors and power devices"),
    ("xilinx.png", "xilinx", "Xilinx",
     "FPGA and programmable logic devices, including Virtex and Spartan series"),
    ("microchip.png", "microchip", "Microchip",
     "Microcontrollers, analog ICs and wireless communication components"),
    ("maxim.png", "maxim", "Maxim Integrated",
     "Analog ICs, sensors, power management chips and wireless communication devices"),
    ("on-semiconductor.png", "onsemiconductor", "ON Semiconductor",
     "Power management ICs, sensors, diodes and power MOSFETs"),
    ("simcom.png", "simcom", "SIMCom",
     "Wireless communication modules: 4G/5G LTE, NB-IoT and Wi-Fi"),
    ("analog-devices.png", "ad", "Analog Devices",
     "Analog and mixed-signal semiconductors, amplifiers, sensors and data converters"),
    ("diodes-inc.png", "diodes", "Diodes Incorporated",
     "Diodes, transistors, rectifiers and power management ICs"),
    ("infineon.png", "infineon", "Infineon",
     "Power MOSFETs, diodes, power management ICs and sensors"),
    ("macom.png", "macom", "MACOM",
     "High-performance RF semiconductors, amplifiers, modems, mixers and optical components"),
    ("micron.png", "micron", "Micron",
     "DRAM, NAND flash, SSD and memory modules"),
    ("atmel.png", "atmel", "Atmel",
     "Microcontrollers, flash memory and touch sensor ICs"),
    ("nvidia.png", "nvidia", "NVIDIA",
     "Graphics processing units, AI accelerators and data-centre platforms"),
    ("mxic.png", "mxic", "Macronix",
     "Flash memory (NOR/NAND), EPROM and EEPROM"),
    ("altera.png", "altera", "Altera",
     "FPGA and programmable logic devices, including Arria and Stratix series"),
    ("cirrus-logic.png", "cirrus-logic", "Cirrus Logic",
     "Audio processors, digital-to-analog converters and amplifiers"),
    ("intersil.png", "intersil", "Intersil",
     "Power management ICs, analog and digital signal processors, amplifiers"),
    ("rohm.png", "rohm", "ROHM",
     "Power MOSFETs, power management ICs, diodes and sensors"),
    ("intel.png", "intel", "Intel",
     "Microprocessors, FPGAs, memory chips and integrated circuits"),
    ("u-blox.png", "", "u-blox",
     "GPS modules and wireless communication modules including Bluetooth, Wi-Fi and LTE"),
    ("silicon-labs.png", "silicon-labs", "Silicon Labs",
     "Wireless communication ICs, microcontrollers and sensors"),
    ("avago.png", "avago", "Avago",
     "Optoelectronics, sensors and wireless communication components"),
    ("melexis.png", "melexis", "Melexis",
     "Smart sensors, automotive sensors and temperature sensing ICs"),
    ("international-rectifier.png", "ir", "International Rectifier",
     "Power semiconductors, including power MOSFETs and power modules"),
    ("issi.png", "issi", "ISSI",
     "DRAM, flash memory and EEPROM"),
    ("sk-hynix.png", "hynix", "SK Hynix",
     "DRAM, NAND flash and solid-state drives"),
    ("renesas.png", "renesas", "Renesas",
     "Microcontrollers, analog ICs, power management chips and sensors"),
    ("cypress.png", "cypress", "Cypress",
     "Semiconductor components, including PSoC microcontrollers"),
    ("broadcom.png", "broadcom", "Broadcom",
     "Wireless communication chips, optoelectronics and broadband components"),
    ("exar.png", "exar", "Exar",
     "Analog ICs, power management chips and data converters"),
    ("yageo.png", "yageo", "YAGEO",
     "Passive components including resistors, capacitors and inductors"),
    ("samsung.jpg", "samsung", "Samsung",
     "Memory chips, semiconductors, displays and batteries"),
    ("te-connectivity.png", "te", "TE Connectivity",
     "Connectors, sensors and electronic components"),
    ("avx.png", "avx", "AVX",
     "Capacitors, ceramic components and connectors"),
    ("kemet.png", "kemet", "KEMET",
     "Capacitors, inductors and filters"),
    ("nichicon.png", "nichicon", "Nichicon",
     "Aluminium electrolytic and solid-state capacitors"),
]

# ---------------------------------------------------------------- 产品组
# name  : 老站显示的类目名
# file  : assets/img/product-groups/ 下的图片
# cat   : 具体分类写 "l1/slug"；新站没有同类目时写 "categories.html#<分组>" 锚点；空字符串则不挂链接
PRODUCT_GROUPS = [
    ("Integrated Circuits (ICs)", "ICs and programmable logic",
     "What the BOM calls ‘logic’ and ‘programmable’: op-amps and buffers, FPGA, PLD, CPLD.",
     [
         ("Linear - Amplifiers - Instrumentation, Op Amp, Buffer Amplifier",
          "linear-amplifiers-instrumentation-op-amp-buffer-.png", "ics/amplifier-ics"),
         ("FPGA (Field Programmable Gate Array)",
          "fpga-field-programmable-gate-array.png", "categories.html#ics"),
         ("Embedded - PLD (Programmable Logic Device)",
          "embedded-pld-programmable-logic-device.png", ""),
         ("Embedded - CPLD (Complex Programmable Logic Device)",
          "embedded-cpld-complex-programmable-logic-device.png", ""),
     ]),
    ("Capacitor", "Capacitors",
     "Seven families that all read ‘capacitor’ on the schematic and behave nothing alike in the circuit.",
     [
         ("Ceramic capacitor", "ceramic-capacitor.png", "capacitors/ceramic-capacitors"),
         ("Tantalum capacitors", "tantalum-capacitors.png", "capacitors/tantalum-capacitors"),
         ("Aluminum electrolytic capacitors", "aluminum-electrolytic-capacitors.png",
          "capacitors/aluminum-capacitors"),
         ("Aluminum-Polymer Capacitors", "aluminum-polymer-capacitors.png",
          "capacitors/aluminum-polymer-capacitors"),
         ("Super capacitor", "super-capacitor.png", "capacitors/electric-double-layer-capacitors-supercaps"),
         ("Niobium Oxide Capacitors", "niobium-oxide-capacitors.png",
          "capacitors/niobium-oxide-capacitors"),
         ("Capacitor ~ Aluminum Capacitor", "capacitor-aluminum-capacitor.png",
          "capacitors/aluminum-capacitors"),
     ]),
    ("Resistor", "Resistors",
     "Four families, chosen by what the resistor has to survive: heat, current, drift or space.",
     [
         ("Thin Film Resistors", "thin-film-resistors.png", "categories.html#resistors"),
         ("Metal Oxide Resistors", "metal-oxide-resistors.png", "categories.html#resistors"),
         ("Current Sense Resistor", "current-sense-resistor.png", "categories.html#resistors"),
         ("MELF Resistors", "melf-resistors.png", "categories.html#resistors"),
     ]),
    ("Connector", "Connectors",
     "The mechanical half of the BOM. Seven families that are routinely confused because they share a pitch.",
     [
         ("USB connector", "usb-connector.png", "connectors-interconnects/usb-dvi-hdmi-connectors"),
         ("Coaxial Connector (RF) - Adapter", "coaxial-connector-rf-adapter.png",
          "connectors-interconnects/coaxial-connectors-rf"),
         ("IC and Device Sockets", "ic-and-device-sockets.png",
          "connectors-interconnects/sockets-for-ics-transistors"),
         ("Memory connector", "memory-connector.png",
          "connectors-interconnects/memory-connectors"),
         ("Battery Holder", "battery-holder.png", "categories.html#connectors-interconnects"),
         ("Terminals", "terminals.png", "connectors-interconnects/terminals"),
         ("Audio buzzer", "audio-buzzer.png", "audio-products/buzzers"),
     ]),
]
