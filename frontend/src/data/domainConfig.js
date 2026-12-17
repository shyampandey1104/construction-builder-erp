    export const APP_META = {
  "title": "BuildStack Construction, EPC & Real Estate Builder ERP",
  "subtitle": "Full-Stack Construction & Developer ERP \u2014 Sites, BOQ Estimation, Contractor RA Bills & Material GRN",
  "brand": "BuildStack",
  "accent": "amber",
  "accentHex": "#d97706",
  "stack": "React 18 \u2022 FastAPI \u2022 Frappe Module"
};

    export const KPI_CARDS = [
  {
    "label": "Active Construction Sites",
    "value": "12",
    "delta": "+2"
  },
  {
    "label": "Certified RA Bills (Q4)",
    "value": "\u20b96.8Cr",
    "delta": "+16.4%"
  },
  {
    "label": "Site Material Value",
    "value": "\u20b91.42Cr",
    "delta": "+4.1%"
  },
  {
    "label": "Daily Labour Strength",
    "value": "685",
    "delta": "+38"
  }
];

    export const REVENUE_SERIES = [
  {
    "month": "Jul",
    "value": 92
  },
  {
    "month": "Aug",
    "value": 108
  },
  {
    "month": "Sep",
    "value": 115
  },
  {
    "month": "Oct",
    "value": 128
  },
  {
    "month": "Nov",
    "value": 141
  },
  {
    "month": "Dec",
    "value": 156
  }
];

    export const MODULES = [
  {
    "key": "projects",
    "label": "Construction Sites",
    "singular": "Site Project",
    "endpoint": "/api/projects",
    "fields": [
      {
        "name": "project_code",
        "label": "Site Code",
        "type": "text",
        "primary": true
      },
      {
        "name": "project_name",
        "label": "Project Name",
        "type": "text",
        "primary": true
      },
      {
        "name": "location",
        "label": "City / Location",
        "type": "text"
      },
      {
        "name": "budget_lakhs",
        "label": "Budget (Lakhs)",
        "type": "number"
      },
      {
        "name": "status",
        "label": "Status",
        "type": "select",
        "options": [
          "In Progress",
          "Active",
          "Completed",
          "Pending"
        ],
        "default": "In Progress"
      }
    ],
    "seed": [
      {
        "id": 1,
        "project_code": "SITE-MUM-01",
        "project_name": "Skyline Greens Tower B",
        "location": "Thane West, Mumbai",
        "budget_lakhs": 2400,
        "status": "In Progress"
      },
      {
        "id": 2,
        "project_code": "SITE-PUN-02",
        "project_name": "Emerald Commercial Hub",
        "location": "Hinjewadi, Pune",
        "budget_lakhs": 1850,
        "status": "In Progress"
      },
      {
        "id": 3,
        "project_code": "SITE-SUR-03",
        "project_name": "Riverfront Villas Phase 1",
        "location": "Vesu, Surat",
        "budget_lakhs": 1120,
        "status": "Active"
      }
    ]
  },
  {
    "key": "ra_bills",
    "label": "Contractor RA Billing",
    "singular": "RA Bill",
    "endpoint": "/api/ra_bills",
    "fields": [
      {
        "name": "bill_no",
        "label": "RA Bill #",
        "type": "text",
        "primary": true
      },
      {
        "name": "contractor",
        "label": "Contractor",
        "type": "text",
        "primary": true
      },
      {
        "name": "site_code",
        "label": "Site",
        "type": "text"
      },
      {
        "name": "certified_amount",
        "label": "Certified (INR)",
        "type": "number"
      },
      {
        "name": "status",
        "label": "Status",
        "type": "select",
        "options": [
          "Approved",
          "Pending",
          "Paid"
        ],
        "default": "Approved"
      }
    ],
    "seed": [
      {
        "id": 1,
        "bill_no": "RA-2026-041",
        "contractor": "Shree Ganesh Civil Works",
        "site_code": "SITE-MUM-01",
        "certified_amount": 1850000,
        "status": "Approved"
      },
      {
        "id": 2,
        "bill_no": "RA-2026-042",
        "contractor": "Apex MEP Contractors",
        "site_code": "SITE-PUN-02",
        "certified_amount": 940000,
        "status": "Pending"
      }
    ]
  },
  {
    "key": "materials",
    "label": "Site Inventory & GRN",
    "singular": "Material GRN",
    "endpoint": "/api/materials",
    "fields": [
      {
        "name": "grn_no",
        "label": "GRN #",
        "type": "text",
        "primary": true
      },
      {
        "name": "material",
        "label": "Material",
        "type": "text",
        "primary": true
      },
      {
        "name": "supplier",
        "label": "Supplier",
        "type": "text"
      },
      {
        "name": "quantity",
        "label": "Quantity",
        "type": "number"
      },
      {
        "name": "status",
        "label": "Status",
        "type": "select",
        "options": [
          "Approved",
          "Pending",
          "Completed"
        ],
        "default": "Approved"
      }
    ],
    "seed": [
      {
        "id": 1,
        "grn_no": "GRN-771",
        "material": "TMT Steel Fe550D 16mm (MT)",
        "supplier": "Tata Tiscon Dealer",
        "quantity": 45,
        "status": "Approved"
      },
      {
        "id": 2,
        "grn_no": "GRN-772",
        "material": "OPC 53 Grade Cement (Bags)",
        "supplier": "UltraTech Depot",
        "quantity": 1200,
        "status": "Approved"
      }
    ]
  },
  {
    "key": "boq",
    "label": "BOQ & Estimation",
    "singular": "BOQ Item",
    "endpoint": "/api/boq",
    "fields": [
      {
        "name": "boq_code",
        "label": "BOQ Code",
        "type": "text",
        "primary": true
      },
      {
        "name": "work_item",
        "label": "Work Description",
        "type": "text",
        "primary": true
      },
      {
        "name": "unit",
        "label": "Unit",
        "type": "text"
      },
      {
        "name": "estimated_cost",
        "label": "Estimate (INR)",
        "type": "number"
      },
      {
        "name": "status",
        "label": "Status",
        "type": "select",
        "options": [
          "Active",
          "Approved",
          "Completed"
        ],
        "default": "Active"
      }
    ],
    "seed": [
      {
        "id": 1,
        "boq_code": "BOQ-RCC-01",
        "work_item": "M35 Grade RCC Slab Casting",
        "unit": "Cu.M",
        "estimated_cost": 4200000,
        "status": "Active"
      },
      {
        "id": 2,
        "boq_code": "BOQ-FIN-09",
        "work_item": "External Texture & Weatherproof Paint",
        "unit": "Sq.Ft",
        "estimated_cost": 1650000,
        "status": "Approved"
      }
    ]
  }
];
