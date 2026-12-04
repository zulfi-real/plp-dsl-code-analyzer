CHECK FUNCTION add_item
    PARAMETER quantity TYPE int
END

CHECK FUNCTION apply_discount
    PARAMETER percentage TYPE float
    RETURN TYPE float
END

CHECK FUNCTION calculate_tax
    PARAMETER tax_rate TYPE float
    RETURN TYPE float
END

CHECK FUNCTION calculate_bulk_price
    PARAMETER discount TYPE float
    RETURN TYPE float
END

CHECK FUNCTION find_order
    PARAMETER order_id TYPE int
END

CHECK CALL calculate_tax
    ARGUMENT 1 TYPE float
END

CHECK CALL process_order
    ARGUMENT 2 TYPE float
END

CHECK CALL Product
    ARGUMENT 1 TYPE int
    ARGUMENT 3 TYPE float
END
