`default_nettype none

module tt_um_example (
    input  wire [7:0] ui_in,    // ui_in[3:0] = A, ui_in[7:4] = B
    output wire [7:0] uo_out,   // uo_out[0] = A>B, uo_out[1] = A==B, uo_out[2] = A<B, uo_out[3] = BTN0
    input  wire [7:0] uio_in,   // uio_in[0] = BTN0
    output wire [7:0] uio_out,  // uio_out[6:1] = 7-seg active-low
    output wire [7:0] uio_oe,
    input  wire       ena,
    input  wire       clk,
    input  wire       rst_n
);

    wire [3:0] num_a = ui_in[3:0];
    wire [3:0] num_b = ui_in[7:4];
    wire       btn0  = uio_in[0];

    wire gt = (num_a > num_b);
    wire eq = (num_a == num_b);
    wire lt = (num_a < num_b);

    wire [3:0] dato_hex = btn0 ? num_b : num_a;

    reg [6:0] seg_n;
    always @(*) begin
        case (dato_hex)
            4'h0:    seg_n = 7'b0000001;
            4'h1:    seg_n = 7'b1001111;
            4'h2:    seg_n = 7'b0010010;
            4'h3:    seg_n = 7'b0000110;
            4'h4:    seg_n = 7'b1001100;
            4'h5:    seg_n = 7'b0100100;
            4'h6:    seg_n = 7'b0100000;
            4'h7:    seg_n = 7'b0001111;
            4'h8:    seg_n = 7'b0000000;
            4'h9:    seg_n = 7'b0000100;
            4'hA:    seg_n = 7'b0001000;
            4'hB:    seg_n = 7'b1100000;
            4'hC:    seg_n = 7'b0110001;
            4'hD:    seg_n = 7'b1000010;
            4'hE:    seg_n = 7'b0110000;
            4'hF:    seg_n = 7'b0111000;
            default: seg_n = 7'b1111111;
        endcase
    end

    assign uo_out[0]   = gt;
    assign uo_out[1]   = eq;
    assign uo_out[2]   = lt;
    assign uo_out[3]   = btn0;
    assign uo_out[7:4] = 4'b0000;

    assign uio_out = {1'b1, seg_n[6:1], 1'b0};
    assign uio_oe  = 8'b11111110;

    wire _unused = &{ena, clk, rst_n, seg_n[0], uio_in[7:1], 1'b0};

endmodule
