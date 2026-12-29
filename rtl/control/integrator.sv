`default_nettype none
module integrator (
    input logic clk, reset, done, good,
    input logic [13:0] x,
    output logic signed [15:0] command,
    output logic fault
);
  // Signed Q8 pixel-equivalent correction. Positive pitch decreases x.
  localparam int Columns = 64;
  localparam int CountsPerPixel = 1 << 8;
  localparam logic signed [16:0] Center = 17'((Columns - 1) * CountsPerPixel / 2);
  localparam logic signed [16:0] Limit = 17'(8 * CountsPerPixel);

  // Widen before subtracting. Arithmetic shift rounds half-counts toward negative infinity.
  wire signed [16:0] error_q8 = $signed({3'b000, x}) - Center;
  wire signed [16:0] half_error = error_q8 >>> 1;
  wire signed [16:0] candidate = $signed({command[15], command}) + half_error;

  function automatic logic signed [15:0] saturate(input logic signed [16:0] value);
    if (value > Limit) saturate = Limit[15:0];
    else if (value < -Limit) saturate = -Limit[15:0];
    else saturate = value[15:0];
  endfunction

  always_ff @(posedge clk) begin
    if (reset) begin
      command <= '0;
      fault <= 1'b0;
    end else if (done) begin
      fault <= !good;
      if (good) command <= saturate(candidate);
    end
  end
endmodule
`default_nettype wire
