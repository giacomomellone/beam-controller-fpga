`default_nettype none
module profiler (
    input logic clk, reset, valid, start, last,
    input logic [7:0] pixel,
    output logic done, good,
    output logic [13:0] x
);
  logic finish, complete;
  logic [19:0] intensity;
  logic [25:0] moment;
  raster acquisition (.clk, .reset, .valid, .start, .last, .pixel,
                      .finish, .complete, .intensity, .moment);

  // Try one quotient bit per cycle, starting at the 32-pixel place.
  localparam int FractionBits = 8;
  localparam int PositionBits = 6 + FractionBits;
  localparam int DividendBits = 26 + FractionBits;
  localparam logic [PositionBits-1:0] FirstBit = 1 << (PositionBits - 1);

  logic [DividendBits-1:0] remainder_q, divisor_q;
  logic [PositionBits-1:0] quotient_q, mask_q;
  wire dividing = |mask_q;
  wire illuminated = |intensity;
  wire take_bit = remainder_q >= divisor_q;
  wire [PositionBits-1:0] quotient_next = take_bit ? quotient_q | mask_q : quotient_q;

  always_ff @(posedge clk) begin
    if (reset) begin
      done <= 0;
      good <= 0;
      x <= 0;
      mask_q <= 0;
      quotient_q <= 0;
      remainder_q <= 0;
      divisor_q <= 0;
    end else begin
      done <= 0;
      good <= 0;
      // A malformed short frame cannot displace an outstanding measurement.
      if (dividing) begin
        quotient_q <= quotient_next;
        if (take_bit) remainder_q <= remainder_q - divisor_q;
        divisor_q <= divisor_q >> 1;
        mask_q <= mask_q >> 1;
        if (mask_q[0]) begin
          done <= 1;
          good <= 1;
          x <= quotient_next;
        end
      end else if (complete && illuminated) begin
        remainder_q <= DividendBits'(moment) << FractionBits;
        divisor_q <= DividendBits'(intensity) << (PositionBits - 1);
        quotient_q <= 0;
        mask_q <= FirstBit;
      end else if (finish) begin
        done <= 1;
        x <= 0;
      end
    end
  end
endmodule
`default_nettype wire
