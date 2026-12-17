try:
    from frappe.model.document import Document
except ImportError:
    class Document:
        pass


class MaterialGrn(Document):
    def validate(self):
        """Domain validation hook before saving Material GRN."""
        pass
